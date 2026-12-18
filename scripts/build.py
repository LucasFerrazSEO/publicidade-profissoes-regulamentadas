"""Build and validate the list of advertising rules by professional council.

Reads data/regras.json (the only source of truth) and:

- validates every council and rule (unique id, required fields, allowed
  status values, every topic present, notes in three languages);
- writes data/regras.csv (one row per council and topic) and
  data/normas.csv (one row per norm);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "regras.json"
RULES_CSV = ROOT / "data" / "regras.csv"
NORMS_CSV = ROOT / "data" / "normas.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

STATUS = {
    "allowed": {"en": "Allowed", "pt": "Permitido", "es": "Permitido"},
    "conditional": {"en": "With conditions", "pt": "Com condições", "es": "Con condiciones"},
    "forbidden": {"en": "Forbidden", "pt": "Vedado", "es": "Prohibido"},
    "silent": {"en": "Not addressed", "pt": "Não tratado", "es": "No tratado"},
    "required": {"en": "Required", "pt": "Obrigatório", "es": "Obligatorio"},
}
REQUIRED = ("id", "acronym", "name", "profession", "norms", "rules", "seo_notes", "checked")

HEAD = {
    "matrix_first": {"en": "Council", "pt": "Conselho", "es": "Consejo"},
    "norms": {
        "en": "| Council | Profession | Norms in force | Checked |",
        "pt": "| Conselho | Profissão | Normas em vigor | Conferido em |",
        "es": "| Consejo | Profesión | Normas vigentes | Verificado el |",
    },
    "rules": {
        "en": "| Topic | Status | What the norm says | Reference |",
        "pt": "| Tema | Situação | O que a norma diz | Referência |",
        "es": "| Tema | Situación | Qué dice la norma | Referencia |",
    },
    "norm_list": {"en": "Norms checked", "pt": "Normas conferidas", "es": "Normas verificadas"},
    "seo": {"en": "In practice for SEO", "pt": "Na prática, para SEO", "es": "En la práctica, para SEO"},
    "learn": {
        "en": "Learn more (Brazilian Portuguese)",
        "pt": "Saiba mais",
        "es": "Más información (en portugués de Brasil)",
    },
    "checked": {"en": "Checked on", "pt": "Conferido em", "es": "Verificado el"},
    "excluded": {
        "en": "| Council or norm | Why it is not in the list |",
        "pt": "| Conselho ou norma | Por que ficou de fora |",
        "es": "| Consejo o norma | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    topics = data["topics"]
    for key, label in topics.items():
        check_text(f"topic {key}", label)
    seen: set[str] = set()
    for c in data["councils"]:
        cid = c.get("id", "?")
        for key in REQUIRED:
            if key not in c:
                fail(f"{cid}: missing field {key}")
        if cid in seen:
            fail(f"duplicate id {cid}")
        seen.add(cid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", cid):
            fail(f"{cid}: id must be kebab-case")
        check_text(f"{cid} profession", c["profession"])
        if not c["norms"]:
            fail(f"{cid}: at least one norm is required")
        for n in c["norms"]:
            for key in ("title", "url", "scope"):
                if key not in n:
                    fail(f"{cid}: norm missing field {key}")
            if not re.match(r"https?://", n["url"]):
                fail(f"{cid}: norm url must start with http")
            check_text(f"{cid} norm {n['title']}", n["scope"])
        for t in topics:
            if t not in c["rules"]:
                fail(f"{cid}: missing rule for topic {t}")
        for t, r in c["rules"].items():
            if t not in topics:
                fail(f"{cid}: topic {t!r} not declared")
            if r.get("status") not in STATUS:
                fail(f"{cid}/{t}: status {r.get('status')!r} not in {sorted(STATUS)}")
            if "ref" not in r:
                fail(f"{cid}/{t}: missing ref")
            if "|" in r["ref"]:
                fail(f"{cid}/{t}: ref contains a pipe")
            check_text(f"{cid}/{t} note", r.get("note", {}))
        if not c["seo_notes"]:
            fail(f"{cid}: at least one SEO note is required")
        for i, s in enumerate(c["seo_notes"]):
            check_text(f"{cid} seo note {i + 1}", s)
        if c.get("learn_more") and not c["learn_more"].startswith("https://"):
            fail(f"{cid}: learn_more must start with https://")
    for e in data["excluded"]:
        check_text(f"excluded {e['name']}", e["reason"])
    return data


def build_rules_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["council_id", "council", "topic", "status", "reference",
                "note_pt", "note_en", "note_es", "norms", "checked"])
    for c in data["councils"]:
        norms = " ; ".join(n["url"] for n in c["norms"])
        for t in data["topics"]:
            r = c["rules"][t]
            w.writerow([c["id"], c["acronym"], t, r["status"], r["ref"],
                        r["note"]["pt"], r["note"]["en"], r["note"]["es"], norms, c["checked"]])
    return buf.getvalue()


def build_norms_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["council_id", "council", "norm", "url", "scope_pt", "scope_en", "scope_es", "checked"])
    for c in data["councils"]:
        for n in c["norms"]:
            w.writerow([c["id"], c["acronym"], n["title"], n["url"],
                        n["scope"]["pt"], n["scope"]["en"], n["scope"]["es"], c["checked"]])
    return buf.getvalue()


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    topics = data["topics"]

    head = f"| {HEAD['matrix_first'][lang]} | " + " | ".join(t[lang] for t in topics.values()) + " |"
    lines = [head, "|" + "---|" * (len(topics) + 1)]
    for c in data["councils"]:
        cells = [STATUS[c["rules"][t]["status"]][lang] for t in topics]
        anchor = re.sub(r"[^a-z0-9-]", "", c["acronym"].lower())
        lines.append(f"| [{c['acronym']}](#{anchor}) | " + " | ".join(cells) + " |")
    out["matrix"] = "\n".join(lines)

    lines = [HEAD["norms"][lang], "|---|---|---|---|"]
    for c in data["councils"]:
        norms = "; ".join(f"[{n['title']}]({n['url']})" for n in c["norms"])
        lines.append(f"| {c['acronym']} | {c['profession'][lang]} | {norms} | {c['checked']} |")
    out["norms"] = "\n".join(lines)

    for c in data["councils"]:
        parts = [f"**{HEAD['norm_list'][lang]}**", ""]
        for n in c["norms"]:
            parts.append(f"- [{n['title']}]({n['url']}): {n['scope'][lang]}")
        parts += ["", HEAD["rules"][lang], "|---|---|---|---|"]
        for t, label in topics.items():
            r = c["rules"][t]
            parts.append(f"| {label[lang]} | {STATUS[r['status']][lang]} | {r['note'][lang]} | {r['ref']} |")
        parts += ["", f"**{HEAD['seo'][lang]}**", ""]
        parts += [f"- {s[lang]}" for s in c["seo_notes"]]
        tail = f"{HEAD['checked'][lang]}: {c['checked']}."
        if c.get("learn_more"):
            tail += f" {HEAD['learn'][lang]}: <{c['learn_more']}>"
        parts += ["", tail]
        out[f"council-{c['id']}"] = "\n".join(parts)

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {RULES_CSV: build_rules_csv(data), NORMS_CSV: build_norms_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    n_rules = len(data["councils"]) * len(data["topics"])
    print(f"ok: {len(data['councils'])} councils, {n_rules} rules, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
