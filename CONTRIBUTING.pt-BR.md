[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, normas que um
conselho publicou ou revisou e sugestões de conselhos para incluir são
bem-vindas por
[GitHub Issues](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/issues)
ou pull request.

## Critérios de inclusão

Um conselho ou uma regra só entra na lista se tudo isto for verdade:

1. É um **conselho profissional brasileiro** (federal) cuja norma rege a
   publicidade da profissão.
2. A norma pode ser **lida em fonte oficial**: site do conselho, sistema
   de normas dele, PDF publicado por ele ou Diário Oficial da União.
3. Cada situação se apoia em **um artigo da norma**. Quando a norma é
   omissa, a situação é "Não tratado".

Post de blog, guia de agência e material de curso não valem como fonte de
regra.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- o conselho e o tema;
- a norma, o artigo e o link para o texto oficial;
- o que mudou e desde quando (data de publicação ou de vigência).

## Pull requests

1. Edite só o `data/regras.json`. As tabelas dos READMEs e os CSVs são
   gerados.
2. Use um `id` novo em kebab-case para conselho novo. Ids existentes não
   mudam.
3. Escreva cada nota nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que a norma diz, com o artigo. Marque qualquer interpretação
  como leitura desta lista.
- Não prometa posição, citação por IA nem qualquer outro resultado.
- Sem link de afiliado, de agência ou de consultor.
- Esta lista não é consultoria jurídica; as notas não devem soar como se
  fossem.
