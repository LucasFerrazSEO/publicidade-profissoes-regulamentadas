[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# publicidade-profissoes-regulamentadas

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/actions/workflows/validate.yml)

Lista curada de las **reglas de publicidad de los consejos profesionales
de Brasil** aplicadas al SEO, al sitio web, al Perfil de Empresa de
Google, a las reseñas en línea, al contenido y a las redes sociales. Para
cada consejo (OAB, CFM, CFO, CFP, CFN, CFC, COFECI, CFMV, COFFITO, CONFEA
y CAU/BR) trae la norma vigente con enlace al texto oficial, lo que dice
sobre testimonios, antes y después, precios, promesa de resultados,
anuncios pagos, reseñas en línea, contenido y número de registro, el
artículo que respalda cada respuesta, notas prácticas de SEO y la fecha
de la verificación.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

> **Esto no es asesoría jurídica.** Es un resumen de las normas, hecho
> para que el trabajo de marketing se mantenga dentro de ellas. Lea la
> norma antes de publicar algo cerca de un límite y, ante la duda,
> consulte al consejo regional o a un abogado.

## De un vistazo

| | |
|---|---|
| Qué es | Lista curada de las reglas de publicidad de los consejos profesionales de Brasil, leídas para SEO, sitio web, Perfil de Empresa de Google, reseñas, contenido y redes |
| Para quién | Profesionales de SEO, agencias, redactores y profesionales que promocionan un servicio regulado en Brasil |
| Problema que resuelve | Saber, antes de publicar una página, un anuncio o un post, qué permite el consejo en testimonios, antes y después, precios, promesas, anuncios pagos, reseñas, contenido e identificación |
| Qué incluye | 11 consejos, 8 temas en cada uno, con situación, artículo y nota en portugués, inglés y español, las normas vigentes con enlace oficial, notas prácticas de SEO y el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Búsqueda de Google, Google Ads, Perfil de Empresa de Google, reseñas de Google Maps, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitaciones | Las normas cambian y los consejos regionales las interpretan. No es asesoría jurídica. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `oab` o `cfm` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Reglas por consejo](#reglas-por-consejo)
- [Cómo leer la tabla](#cómo-leer-la-tabla)
- [Normas vigentes](#normas-vigentes)
- [Reglas que valen para toda profesión](#reglas-que-valen-para-toda-profesión)
- [Por dónde empezar](#por-dónde-empezar)
- [Consejos](#consejos)
- [Evaluados y dejados fuera](#evaluados-y-dejados-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de los archivos](#formatos-de-los-archivos)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Reglas por consejo

<!-- BEGIN:matrix -->
| Consejo | Testimonios | Antes y después | Precio y promociones | Promesa de resultados | Anuncios pagos y redes | Reseñas en línea | Sitio y contenido | Número de registro |
|---|---|---|---|---|---|---|---|---|
| [OAB](#oab) | Prohibido | Prohibido | Prohibido | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [CFM](#cfm) | Con condiciones | Con condiciones | Con condiciones | Prohibido | Permitido | No tratado | Con condiciones | Obligatorio |
| [CFO](#cfo) | No tratado | Con condiciones | Prohibido | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [CFP](#cfp) | Con condiciones | Prohibido | Prohibido | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [CFN](#cfn) | No tratado | Prohibido | Prohibido | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [CFC](#cfc) | No tratado | No tratado | No tratado | No tratado | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [COFECI](#cofeci) | No tratado | No tratado | No tratado | No tratado | Con condiciones | No tratado | No tratado | Obligatorio |
| [CFMV](#cfmv) | Con condiciones | Con condiciones | Con condiciones | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [COFFITO](#coffito) | Con condiciones | Con condiciones | Con condiciones | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [CONFEA](#confea) | No tratado | No tratado | No tratado | No tratado | No tratado | No tratado | Con condiciones | No tratado |
| [CAU/BR](#caubr) | No tratado | No tratado | No tratado | No tratado | No tratado | No tratado | Con condiciones | Obligatorio |
<!-- END:matrix -->

## Cómo leer la tabla

- **Permitido.** La norma lo permite, dentro de sus límites generales.
- **Con condiciones.** La norma lo permite solo bajo ciertas condiciones,
  descritas en la sección del consejo.
- **Prohibido.** La norma lo prohíbe, por su nombre o mediante una regla
  que lo alcanza. La sección dice cuál.
- **No tratado.** La norma no habla del tema. Eso no es un permiso: las
  reglas generales del consejo, el Código de Defensa del Consumidor y las
  políticas de la plataforma siguen vigentes.
- **Obligatorio.** La norma lo exige en toda pieza publicitaria.

Los temas son: testimonios de clientes o pacientes, imágenes de antes y
después, precio y promociones (incluidos la gratuidad y los descuentos),
promesa o garantía de resultados, anuncios pagos y redes sociales,
reseñas en línea (Google y plataformas similares), sitio y contenido
(blog, artículos, publicaciones educativas) y el número de registro en
la publicidad.

## Normas vigentes

<!-- BEGIN:norms -->
| Consejo | Profesión | Normas vigentes | Verificado el |
|---|---|---|---|
| OAB | Abogacía | [Provimento CFOAB 205/2021](https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021); [Código de Ética e Disciplina (Resolução CFOAB 02/2015), arts. 39 a 47-A](https://www.oab.org.br/leisnormas/legislacao/resolucoes/02-2015) | 2026-12-18 |
| CFM | Medicina | [Resolução CFM 2.336/2023](https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf); [Manual de Publicidade Médica (Codame)](https://publicidademedica.cfm.org.br/) | 2026-12-18 |
| CFO | Odontología | [Código de Ética Odontológica (Resolução CFO-118/2012), arts. 41 a 49](https://website.cfo.org.br/wp-content/uploads/2018/03/codigo_etica.pdf); [Resolução CFO-196/2019](https://website.cfo.org.br/wp-content/uploads/2019/01/Resolu%c3%a7%c3%a3o-CFO-196-2019.pdf); [Resolução CFO-SEC-271/2025](https://sistemas.cfo.org.br/visualizar/atos/RESOLU%C3%87%C3%83O/SEC/2025/271) | 2026-12-18 |
| CFP | Psicología | [Código de Ética Profissional do Psicólogo (Resolução CFP 010/2005)](https://site.cfp.org.br/wp-content/uploads/2012/07/codigo-de-etica-psicologia-1.pdf); [Nota Técnica CFP 1/2022](https://site.cfp.org.br/wp-content/uploads/2022/06/SEI_CFP-0612475-Nota-Tecnica.pdf) | 2026-12-18 |
| CFN | Nutrición | [Código de Ética e de Conduta do Nutricionista (Resolução CFN 599/2018)](https://cfn.org.br/wp-content/uploads/resolucoes/Res_599_2018.html); [Resolução CFN 856/2026 (novo código, ainda sem vigência)](https://sisnormas.cfn.org.br/viewPage.html?id=856) | 2026-12-18 |
| CFC | Contabilidad | [Código de Ética Profissional do Contador (NBC PG 01)](https://cfc.org.br/tecnica/codigo-de-etica-profissional/) | 2026-12-18 |
| COFECI | Corretaje inmobiliario | [Código de Ética Profissional (Resolução COFECI 326/1992)](https://intranet.cofeci.gov.br/resolucaovirtual/pdf/livrodigital.pdf); [Resolução COFECI 1.065/2007](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_1065_07_nova.pdf); [Resolução COFECI 458/1995](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_0458_95_nova.pdf) | 2026-12-18 |
| CFMV | Medicina veterinaria y zootecnia | [Resolução CFMV 1.649/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1649.pdf); [Resolução CFMV 1.675/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1675.pdf); [Código de Ética do Médico Veterinário (Resolução CFMV 1.138/2016)](https://manual.cfmv.gov.br/arquivos/resolucao/1138.pdf) | 2026-12-18 |
| COFFITO | Fisioterapia y terapia ocupacional | [Resolução COFFITO 424/2013 (Código de Ética da Fisioterapia)](https://www.coffito.gov.br/nsite/?p=3187); [Resolução COFFITO 425/2013 (Código de Ética da Terapia Ocupacional)](https://www.coffito.gov.br/nsite/?p=3188); [Resolução COFFITO 532/2021](https://www.coffito.gov.br/nsite/?p=18752) | 2026-12-18 |
| CONFEA | Ingeniería y agronomía | [Código de Ética Profissional (Resolução Confea 1.002/2002)](https://normativos.confea.org.br/Ementas/Visualizar?id=542) | 2026-12-18 |
| CAU/BR | Arquitectura y urbanismo | [Código de Ética e Disciplina (Resolução CAU/BR 52/2013)](https://transparencia.caubr.gov.br/resolucao52/); [Resolução CAU/BR 198/2020, art. 39](https://transparencia.caubr.gov.br/resolucao198/) | 2026-12-18 |
<!-- END:norms -->

## Reglas que valen para toda profesión

La norma del consejo es una capa. Estas valen además de ella, para toda
profesión de la lista:

- **Reseñas de Google.** La
  [política de contenido prohibido y restringido de Google Maps](https://support.google.com/contributionpolicy/answer/7400114)
  no permite ofrecer incentivos (pago, descuentos, regalos o servicios) a
  cambio de una reseña, desalentar las reseñas negativas ni pedirlas solo
  a los clientes satisfechos. Pedir a todos los clientes una reseña
  honesta está dentro de la política de Google; lo que dice el consejo
  está en cada sección.
- **Defensa del consumidor.** El Código de Defensa del Consumidor de
  Brasil ([Ley 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm))
  prohíbe la publicidad engañosa y la abusiva en cualquier negocio
  (art. 37).
- **Datos personales.** Las fotos, los detalles de casos y los datos de
  salud de clientes o pacientes son datos personales según la
  [LGPD (Ley 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm),
  y los datos de salud son datos personales sensibles. Aunque el consejo
  permita la imagen, el consentimiento por escrito sigue siendo necesario.

## Por dónde empezar

1. Busque el consejo de la profesión en [la tabla](#reglas-por-consejo) y
   abra la norma enlazada en su sección.
2. Ponga la identificación que exige la norma (nombre, número de
   registro, especialidad cuando está registrada) en el pie del sitio, en
   la página sobre nosotros y en la página principal de cada perfil. Los
   mismos datos en todas partes también ayudan a buscadores e IA a
   vincular al profesional con la entidad correcta.
3. Revise el title, el H1, la meta description y el nombre y las
   publicaciones del Perfil de Empresa: especialidad, precio, promociones
   y promesas suelen aparecer ahí primero.
4. Revise las galerías de antes y después, los bloques de testimonios y
   los widgets de reseñas contra las reglas del consejo sobre testimonios
   e imágenes.
5. Revise el texto de los anuncios y de las publicaciones impulsadas
   contra las reglas de anuncios pagos y de precios.
6. Anote la fecha en que verificó la norma. Los consejos revisan sus
   reglas, y varios tenían una revisión en curso cuando se hizo esta
   lista.

## Consejos

### OAB

<!-- BEGIN:council-oab -->
**Normas verificadas**

- [Provimento CFOAB 205/2021](https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021): publicidad e información de la abogacía, publicado el 21/07/2021 y vigente 30 días después, en lugar del Provimento 94/2000. La OAB anunció una revisión en diciembre de 2025, sin texto nuevo publicado en la fecha de la verificación.
- [Código de Ética e Disciplina (Resolução CFOAB 02/2015), arts. 39 a 47-A](https://www.oab.org.br/leisnormas/legislacao/resolucoes/02-2015): capítulo de la publicidad profesional del código de ética de la OAB, aplicado junto con el Provimento.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Prohibido | La palabra testimonio no aparece en la norma, pero prohíbe mencionar casos concretos, resultados obtenidos y listas de clientes, que es lo que suele traer un testimonio de cliente. | Prov. 205/2021 arts. 4º §2º, 5º §3º e 6º; CED art. 42 IV |
| Antes y después | Prohibido | No es un tema de la abogacía en sí. El equivalente, mostrar el resultado de un caso o una decisión obtenida, está prohibido. | Prov. 205/2021 arts. 4º §2º, 5º §3º e 6º |
| Precio y promociones | Prohibido | Ninguna referencia, directa o indirecta, a honorarios, forma de pago, gratuidad, descuentos o rebajas como forma de captar clientes. | Prov. 205/2021 art. 3º I; CED art. 39 |
| Promesa de resultados | Prohibido | Prometer resultados está prohibido, igual que las expresiones persuasivas, el autoelogio y la comparación con otros abogados. | Prov. 205/2021 arts. 3º II e IV e 6º |
| Anuncios pagos y redes | Con condiciones | El anuncio pago está permitido sin mercantilización. El anexo permite comprar palabras clave, como en Google Ads, cuando el anuncio responde a una búsqueda iniciada por el potencial cliente y las palabras son éticas, y permite impulsar publicaciones que no ofrezcan servicios jurídicos. El anuncio ostensivo en plataformas de video y pagar para aparecer en rankings o premios están prohibidos. | Prov. 205/2021 arts. 4º e 5º e Anexo Único |
| Reseñas en línea | No tratado | Ni el Provimento ni el código hablan de reseñas en línea. Las reglas más cercanas son las prohibiciones de captación, de mención de resultados y de listas de clientes (CED art. 42 IV). Esa relación es lectura de esta lista, no texto de la norma. | n/a |
| Sitio y contenido | Con condiciones | El marketing de contenidos jurídicos está previsto en la norma y se permite cuando es técnico, informativo y sobrio, sin incitar al litigio ni a la contratación. Un artículo en la prensa o en internet no lleva dirección ni teléfono; el e-mail, el sitio y las redes pueden aparecer como información. | Prov. 205/2021 arts. 2º II e V, 3º §1º e 4º; CED arts. 40 V, 41 e 46 |
| Número de registro | Obligatorio | La publicidad lleva el nombre del abogado o de la sociedad y el número de inscripción en la OAB. Especialidad solo con título certificado o notoria especialización, y todo título debe ser verdadero y comprobable. | CED art. 44; Prov. 205/2021 arts. 3º III e 4º §1º |

**En la práctica, para SEO**

- El anuncio de búsqueda por palabra clave es el canal pago que el anexo cita como permitido. Elija palabras ligadas a la duda jurídica, nunca a honorarios o consulta gratis.
- Las páginas de área de práctica y los artículos funcionan como marketing de contenidos: explicar el derecho y el procedimiento, sin llamado a contratar, honorarios ni resultados de casos.
- En el Perfil de Empresa de Google, mantenga las publicaciones sobrias y sin ofertas. Al responder una reseña, no confirme detalles del caso, por el secreto profesional.
- Los sitios de rankings y premios que cobran por el lugar están prohibidos por el art. 5º §1º, lo que también los saca de la lista de tácticas de link building.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-advogados/>
<!-- END:council-oab -->

### CFM

<!-- BEGIN:council-cfm -->
**Normas verificadas**

- [Resolução CFM 2.336/2023](https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf): publicidad y propaganda médicas, firmada el 13/07/2023, publicada en el DOU el 13/09/2023 y vigente 180 días después de la publicación, en lugar de las Resoluciones 1.974/2011, 2.126/2015 y 2.133/2015.
- [Manual de Publicidade Médica (Codame)](https://publicidademedica.cfm.org.br/): resolución comentada y guía práctica del CFM. El art. 2º de la resolución obliga al médico a seguir el manual.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | Los testimonios y autorretratos de pacientes republicados deben ser sobrios, sin adjetivos que denoten superioridad o promesa de resultados. La publicación de un paciente republicada pasa a ser del médico, y el manual considera reiterado republicar elogios más de dos veces por semestre. | Res. 2.336/2023 arts. 8º §§3º e 4º e 14 II g; Manual, cap. 7 |
| Antes y después | Con condiciones | Permitido solo con finalidad educativa: texto sobre indicaciones y complicaciones, imágenes que incluyan evoluciones satisfactorias e insatisfactorias, sin identificar al paciente y sin edición ni mejora de las imágenes. | Res. 2.336/2023 art. 14 II |
| Precio y promociones | Con condiciones | El valor de la consulta y las formas de pago pueden divulgarse, y los descuentos pueden anunciarse en campañas promocionales, sin ventas atadas ni premios. Anunciar servicios gratuitos en el consultorio privado es competencia desleal. | Res. 2.336/2023 arts. 9º VI a VIII e 11 §4º c |
| Promesa de resultados | Prohibido | Garantizar, prometer o insinuar buenos resultados del tratamiento está prohibido, igual que las imágenes que sugieran un resultado garantizado. | Res. 2.336/2023 art. 11 XII |
| Anuncios pagos y redes | Permitido | Comprar espacio en cualquier medio y hacer publicidad en las redes propias para formar clientela están permitidos, dentro de los límites de contenido del art. 11. La norma no menciona Google Ads ni Meta Ads por su nombre. | Res. 2.336/2023 arts. 8º e 13 II e III |
| Reseñas en línea | No tratado | La resolución no habla de plataformas de reseñas. Las reglas más cercanas son las de elogios y republicaciones de pacientes (art. 8º §§3º e 4º). | n/a |
| Sitio y contenido | Con condiciones | El sitio y el blog cuentan como redes propias del médico, y el contenido académico o educativo está permitido, con identificación en la página principal. Entrevistas y artículos en medios de terceros no llevan dirección ni teléfono. | Res. 2.336/2023 arts. 6º, 8º §1º, 10 e 13 III |
| Número de registro | Obligatorio | Toda pieza lleva el nombre, el CRM con la palabra MÉDICO y, cuando está registrada, la especialidad seguida del RQE. El médico con posgrado lato sensu sin RQE escribe NÃO ESPECIALISTA después de él. | Res. 2.336/2023 arts. 4º, 11 I e 13 §1º |

**En la práctica, para SEO**

- La palabra especialista en el title, en el H1 o en el nombre del Perfil de Empresa exige RQE. Sin él, la norma también prohíbe decir que trata órganos o enfermedades específicos (art. 11 I).
- Ponga nombre, CRM y RQE en el pie del sitio y en la página principal de cada perfil, lo que también ayuda a los buscadores a confirmar la entidad profesional.
- Las páginas de tratamiento con antes y después necesitan los elementos educativos del art. 14. Las listas como mejor médico o médico del año están prohibidas (art. 11 XIII).

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-medicos/>
<!-- END:council-cfm -->

### CFO

<!-- BEGIN:council-cfo -->
**Normas verificadas**

- [Código de Ética Odontológica (Resolução CFO-118/2012), arts. 41 a 49](https://website.cfo.org.br/wp-content/uploads/2018/03/codigo_etica.pdf): capítulo de la publicidad del código de ética, vigente desde el 01/01/2013. El PDF del sitio del CFO no incluye los cambios de 2025.
- [Resolução CFO-196/2019](https://website.cfo.org.br/wp-content/uploads/2019/01/Resolu%c3%a7%c3%a3o-CFO-196-2019.pdf): autoriza selfies e imágenes del diagnóstico y de la conclusión del tratamiento, con consentimiento informado del paciente.
- [Resolução CFO-SEC-271/2025](https://sistemas.cfo.org.br/visualizar/atos/RESOLU%C3%87%C3%83O/SEC/2025/271): cambios en el código tras una decisión del CADE, del 18/06/2025: quitó las tarjetas de descuento, el correo directo por internet y los sitios de compra colectiva de las prohibiciones del art. 44 XIV y derogó el art. 32 XIII.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | El testimonio no se menciona. El código prohíbe identificar al paciente, salvo con consentimiento informado y nunca para autopromoción, y prohíbe divulgar resultados clínicos en medios de comunicación masiva. | CEO art. 44 V e VI; Res. 196/2019 art. 2º §1º |
| Antes y después | Con condiciones | El código prohíbe imágenes y expresiones de antes y después. La Res. 196/2019 pasó a permitir imágenes del diagnóstico y de la conclusión del tratamiento con consentimiento, pero no del procedimiento en sí. Las normas verificadas no concilian los dos textos; consulte al consejo regional (CRO) antes de usar la expresión antes e depois. | CEO art. 44 I e XII; Res. 196/2019 arts. 2º e 3º |
| Precio y promociones | Prohibido | El precio, los servicios gratuitos y las formas de pago en la publicidad siguen prohibidos, porque el art. 44 I no cambió en 2025. La Res. 271/2025 quitó solo las prohibiciones de tarjetas de descuento. Sorteos, premios y vales de regalo siguen prohibidos. | CEO arts. 20 VIII e X e 44 I e IX |
| Promesa de resultados | Prohibido | Prometer resultados está prohibido, junto con el sensacionalismo, la autopromoción y las técnicas sin comprobación científica. | Res. 196/2019 art. 2º §1º; CEO art. 44 I, III e VII |
| Anuncios pagos y redes | Con condiciones | La publicidad puede hacerse en cualquier medio, siempre que se cumpla el código. Los anuncios pagos y el impulso de publicaciones no se mencionan. El telemarketing activo, los altavoces y los portadores de carteles están prohibidos. | CEO arts. 42 e 44 XIV |
| Reseñas en línea | No tratado | El código y la Res. 196/2019 no hablan de reseñas en línea. Identificar al paciente solo con consentimiento (art. 44 VI) es la regla más cercana, según la lectura de esta lista. | n/a |
| Sitio y contenido | Con condiciones | Permitido con identificación. La participación en los medios debe solo informar al público, sin consulta, diagnóstico ni resultados clínicos, y las entrevistas o charlas no anuncian dirección, e-mail ni teléfono. | CEO arts. 42, 43, 44 V e 47 |
| Número de registro | Obligatorio | Nombre, número de inscripción y la profesión en toda pieza. Especialidad solo cuando está registrada en el consejo, y la clínica solo menciona una especialidad si tiene un profesional inscrito en ella. | CEO arts. 43 e 44 II; Res. 196/2019 art. 4º |

**En la práctica, para SEO**

- Las páginas de implantes, ortodoncia y otras especialidades necesitan en el equipo un dentista inscrito en esa especialidad.
- Deje el precio y la palabra promoção fuera del title, de la meta description, de los anuncios y de las publicaciones del Perfil de Empresa.
- El CFO creó en 2025 un grupo para revisar el capítulo de publicidad (Decisão CFO 05/2025). Vuelva a verificar la norma antes de una campaña.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-dentistas/>
<!-- END:council-cfo -->

### CFP

<!-- BEGIN:council-cfp -->
**Normas verificadas**

- [Código de Ética Profissional do Psicólogo (Resolução CFP 010/2005)](https://site.cfp.org.br/wp-content/uploads/2012/07/codigo-de-etica-psicologia-1.pdf): código de ética vigente desde el 27/08/2005. El art. 20 trata de la publicidad.
- [Nota Técnica CFP 1/2022](https://site.cfp.org.br/wp-content/uploads/2022/06/SEI_CFP-0612475-Nota-Tecnica.pdf): orientación oficial sobre el uso profesional de las redes sociales y la publicidad, del 21/06/2022. Es una nota técnica, no una resolución.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | La nota técnica dice que el psicólogo no usa testimonios ni fotos de las personas atendidas. Con consentimiento expreso por escrito está permitido, pero no recomendado. El código prohíbe presentar resultados de forma que exponga a las personas. | Nota Técnica 1/2022; CEPP arts. 2º q e 9º |
| Antes y después | Prohibido | No se menciona con ese nombre. Exponer a la persona atendida y prever resultados están prohibidos, lo que alcanza el contenido de antes y después. | CEPP arts. 2º q, 9º e 20 e |
| Precio y promociones | Prohibido | El precio no puede usarse como propaganda. La nota técnica también descarta el precio social, los descuentos, los paquetes promocionales, los cupones y los sorteos. Los convenios con instituciones pueden divulgarse. | CEPP art. 20 d; Nota Técnica 1/2022 |
| Promesa de resultados | Prohibido | Nada de previsión taxativa de resultados ni de divulgación sensacionalista. | CEPP art. 20 e e h |
| Anuncios pagos y redes | Con condiciones | La publicidad por cualquier medio está permitida dentro del art. 20. El impulso pago no se menciona. Cuando una empresa de marketing gestiona el perfil, la responsabilidad sigue siendo del psicólogo. | CEPP art. 20; Nota Técnica 1/2022 |
| Reseñas en línea | No tratado | Las reseñas publicadas por terceros en plataformas no se tratan. Republicarlas en el sitio o en publicaciones funciona como testimonio, que la nota técnica desaconseja, según la lectura de esta lista. | n/a |
| Sitio y contenido | Con condiciones | El contenido que difunde conocimiento sobre la profesión se incentiva, solo con técnicas reconocidas. Los instrumentos y técnicas exclusivos de la profesión no pueden divulgarse a legos. | CEPP arts. 18, 19 e 20 c |
| Número de registro | Obligatorio | Nombre completo, el CRP y el número de registro en toda divulgación, y solo los títulos que el psicólogo posea. El apodo o el logotipo se permiten cuando están ligados a esos datos. | CEPP art. 20 a e b; Nota Técnica 1/2022 |

**En la práctica, para SEO**

- Deje expresiones como atendimento com desconto, valor acessível y pacote fuera de títulos, anuncios y publicaciones del Perfil de Empresa.
- Las páginas por enfoque o demanda (TCC, ansiedad, pareja) funcionan como información. Evite promesas como superar la ansiedad en un número fijo de sesiones.
- Muestre el nombre completo y el CRP en todas las páginas y perfiles, de la misma forma en todos, lo que también mantiene la entidad profesional consistente para los buscadores.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-psicologos/>
<!-- END:council-cfp -->

### CFN

<!-- BEGIN:council-cfn -->
**Normas verificadas**

- [Código de Ética e de Conduta do Nutricionista (Resolução CFN 599/2018)](https://cfn.org.br/wp-content/uploads/resolucoes/Res_599_2018.html): código de ética vigente en la fecha de la verificación. El capítulo IV, arts. 53 a 58, trata de los medios de comunicación y las redes sociales.
- [Resolução CFN 856/2026 (novo código, ainda sem vigência)](https://sisnormas.cfn.org.br/viewPage.html?id=856): código nuevo publicado en el DOU el 28/04/2026, que deroga la Res. 599/2018. La Res. CFN 858/2026 aplazó su vigencia al 23/01/2027, y el texto todavía puede cambiar tras la consulta pública.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | El testimonio no se menciona. Los datos de investigación pueden divulgarse con autorización escrita de los participantes, y las imágenes corporales que atribuyan resultados están prohibidas aun con autorización. | Res. 599/2018 arts. 54 e 58 |
| Antes y después | Prohibido | Divulgar imágenes corporales propias o de terceros que atribuyan resultados a productos, técnicas o protocolos está prohibido, aun con autorización escrita. La excepción son los eventos y publicaciones científicas. El código nuevo mantiene la prohibición y la extiende a exámenes, gráficos e imágenes generadas por IA (Res. 856/2026 art. 69). | Res. 599/2018 art. 58 |
| Precio y promociones | Prohibido | Usar el valor de los honorarios, promociones y sorteos como publicidad está prohibido. A partir del 23/01/2027, el código nuevo permite divulgar precios sin términos engañosos y mantiene prohibidas las ofertas, promociones y sorteos (Res. 856/2026 art. 68). | Res. 599/2018 art. 57 |
| Promesa de resultados | Prohibido | Los mensajes engañosos o sensacionalistas y la alegación de exclusividad o de resultados garantizados están prohibidos. Una orientación específica debe informar que los resultados pueden no ser iguales para todos. | Res. 599/2018 arts. 55 e 56 |
| Anuncios pagos y redes | Con condiciones | Las redes sociales, las aplicaciones y los medios digitales están en el capítulo, con el profesional plenamente responsable de la información. El impulso pago no se menciona. Asociar la propia imagen para promocionar marcas de alimentos, suplementos o equipos está prohibido. | Res. 599/2018 arts. 53 a 58 e 60 |
| Reseñas en línea | No tratado | Ni el código vigente ni el código nuevo hablan de reseñas en línea. | n/a |
| Sitio y contenido | Con condiciones | La calificación, las técnicas, los protocolos y los beneficios de la alimentación pueden divulgarse. El objetivo principal debe ser la promoción de la salud y la educación alimentaria, con respaldo técnico y científico. | Res. 599/2018 arts. 54 e 55 |
| Número de registro | Obligatorio | El código vigente exige nombre, profesión y número del CRN en el ejercicio profesional. El código nuevo menciona expresamente los medios físicos y virtuales. | Res. 599/2018 art. 21; Res. 856/2026 art. 24 |

**En la práctica, para SEO**

- Las páginas de resultados y las galerías de antes y después quedan fuera para los nutricionistas, con el código vigente y con el nuevo. Explique el método y el seguimiento en su lugar.
- Las recetas y los contenidos que muestran marcas de productos requieren cuidado: promocionar marcas está prohibido, y usar envases en educación alimentaria exige más de una marca (art. 59).
- Planifique una revisión del sitio para el 23/01/2027, cuando se espera que entre en vigor el código nuevo, sobre todo si la idea es publicar precios.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-nutricionistas/>
<!-- END:council-cfn -->

### CFC

<!-- BEGIN:council-cfc -->
**Normas verificadas**

- [Código de Ética Profissional do Contador (NBC PG 01)](https://cfc.org.br/tecnica/codigo-de-etica-profissional/): código de ética del 07/02/2019, publicado en el DOU el 14/02/2019 y vigente desde el 01/06/2019, en lugar de la Res. CFC 803/1996. Los ítems 11 a 15 tratan del valor y la publicidad de los servicios.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | El testimonio no se menciona. Valen los límites generales del ítem 15: sin afirmaciones desproporcionadas ni acciones comerciales que engañen. | NBC PG 01 item 15 |
| Antes y después | No tratado | No tratado y no es un tema de la profesión en sí. | n/a |
| Precio y promociones | No tratado | Divulgar precios no se trata. La publicidad no puede mercantilizar el servicio (ítem 11) ni usar acciones comerciales que engañen (ítem 15). La prohibición de precios viles que algunas guías todavía citan venía de la Res. 803/1996, derogada en 2019. | NBC PG 01 itens 11 e 15 |
| Promesa de resultados | No tratado | La promesa de resultados no se menciona. Las afirmaciones desproporcionadas sobre servicios, capacitación o experiencia están prohibidas. | NBC PG 01 item 15 a |
| Anuncios pagos y redes | Con condiciones | La publicidad debe ser informativa, moderada y discreta, de naturaleza técnica y científica, y el profesional guarda los datos que respaldan el mensaje. Los anuncios pagos y las redes no se mencionan. Valen el Código de Defensa del Consumidor y las reglas de competencia desleal. | NBC PG 01 itens 11 a 14 |
| Reseñas en línea | No tratado | El código no trata de reseñas en línea. | n/a |
| Sitio y contenido | Con condiciones | El contenido informativo y técnico está dentro del código. Las comparaciones que desprecien a otros profesionales están prohibidas. | NBC PG 01 itens 11 a 13 e 15 b |
| Número de registro | Obligatorio | El código pide el número de registro en el CRC en todo anuncio. Este ítem se leyó en una copia del texto publicado, no en la página del CFC verificada; confírmelo allí. | NBC PG 01 item 4 r |

**En la práctica, para SEO**

- El código deja espacio para páginas de servicio con precio, siempre que el tono sea informativo y nada engañe. Evite superlativos como la mejor contabilidad en títulos y anuncios.
- Las guías que citan precios viles o la prohibición de captar clientes se basan en la Res. 803/1996, que ya no está vigente.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-contadores/>
<!-- END:council-cfc -->

### COFECI

<!-- BEGIN:council-cofeci -->
**Normas verificadas**

- [Código de Ética Profissional (Resolução COFECI 326/1992)](https://intranet.cofeci.gov.br/resolucaovirtual/pdf/livrodigital.pdf): código de ética de los corredores inmobiliarios, publicado en el DOU el 08/07/1992, leído en la compilación oficial del COFECI.
- [Resolução COFECI 1.065/2007](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_1065_07_nova.pdf): nombre y número del CRECI en la publicidad, publicada en el DOU el 24/10/2007, con el art. 2º modificado por la Res. 1.402/2017.
- [Resolução COFECI 458/1995](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_0458_95_nova.pdf): anuncio de inmuebles, con redacción de la Res. 1.404/2018: solo el corredor con contrato escrito de intermediación puede anunciar el inmueble.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Las normas verificadas no tratan de testimonios. | n/a |
| Antes y después | No tratado | No tratado y no es un tema de la profesión en sí. | n/a |
| Precio y promociones | No tratado | Las normas verificadas no tratan de divulgar comisiones o precios. Las tablas de honorarios son asunto de cada CRECI y no fueron verificadas. | n/a |
| Promesa de resultados | No tratado | La promesa de resultados no se menciona. Anunciar de forma capciosa y practicar competencia desleal con colegas están prohibidos. | Código art. 6º X e XVII |
| Anuncios pagos y redes | Con condiciones | El inmueble solo puede anunciarlo un corredor con contrato escrito de intermediación, con el número del CRECI en el anuncio. Los anuncios pagos y las redes no se mencionan; la regla de identificación vale para cualquier tipo de divulgación. | Res. 458/1995; Res. 1.065/2007 art. 7º |
| Reseñas en línea | No tratado | Las normas verificadas no tratan de reseñas en línea. | n/a |
| Sitio y contenido | No tratado | El sitio y el contenido no se tratan, salvo la identificación exigida en cualquier divulgación. | n/a |
| Número de registro | Obligatorio | Toda divulgación lleva el nombre seguido del número del CRECI, con un tamaño mínimo del 25% del nombre, y la letra J para personas jurídicas. En los medios hablados el número se dice en voz alta. El nombre de fantasía exige registro previo en el CRECI. | Res. 1.065/2007 arts. 2º, 5º e 7º |

**En la práctica, para SEO**

- Las páginas de inmuebles, los anuncios en portales y los anuncios pagos necesitan el número del CRECI, y solo entran inmuebles con contrato escrito de intermediación.
- Use el mismo nombre y número del CRECI en el sitio, el Perfil de Empresa y los portales, lo que también mantiene la entidad de la empresa consistente para los buscadores.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-imobiliarias/>
<!-- END:council-cofeci -->

### CFMV

<!-- BEGIN:council-cfmv -->
**Normas verificadas**

- [Resolução CFMV 1.649/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1649.pdf): propaganda y publicidad en la medicina veterinaria y la zootecnia, del 13/06/2025, publicada en el DOU el 18/06/2025 y vigente 120 días después.
- [Resolução CFMV 1.675/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1675.pdf): del 03/11/2025: nueva redacción del art. 14 del código de ética, prohibición de divulgar descuentos promocionales y derogación de la antigua norma de publicidad, la Res. 780/2004.
- [Código de Ética do Médico Veterinário (Resolução CFMV 1.138/2016)](https://manual.cfmv.gov.br/arquivos/resolucao/1138.pdf): código de ética vigente desde el 09/09/2017. El PDF todavía muestra el art. 14 con la redacción antigua.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | Permitido con autorización expresa del tutor, sin promesa de resultados ni sensacionalismo. La publicación de un cliente republicada pasa a ser del propio veterinario. | Res. 1.649/2025 arts. 5º e 6º I e III; Código art. 11 I |
| Antes y después | Con condiciones | La resolución no menciona el tema. El Manual de Publicidad del CFMV, que es orientativo y no norma, lo permite con autorización expresa del responsable, finalidad educativa, sin imágenes impactantes y sin promesa de resultados. | Res. 1.649/2025 arts. 6º e 8º; Código art. 11 I; Manual de Publicidade |
| Precio y promociones | Con condiciones | El precio de cirugías o procedimientos que exigen evaluación previa del animal está prohibido. El manual permite precios de consulta, vacuna y examen en términos discretos. Los servicios gratuitos, los precios promocionales y los descuentos están prohibidos. | Res. 1.649/2025 art. 6º V e VI; Código arts. 13, 14 e 15; Res. 1.267/2019 art. 21 VII |
| Promesa de resultados | Prohibido | Participar en publicidad de productos o servicios que garanticen resultados está prohibido, igual que los tratamientos sin comprobación científica. | Res. 1.649/2025 art. 6º III e IV |
| Anuncios pagos y redes | Con condiciones | La resolución vale para la publicidad en cualquier medio, redes sociales incluidas, con todas sus prohibiciones y la identificación del art. 4º. Los anuncios pagos y el impulso no se mencionan. | Res. 1.649/2025 arts. 2º VIII e IX, 4º e 5º |
| Reseñas en línea | No tratado | Las plataformas de reseñas no se tratan. Republicar un elogio o una crítica la convierte en publicación del propio veterinario (art. 5º). | n/a |
| Sitio y contenido | Con condiciones | Los artículos y la información se permiten en términos elevados y discretos, sin competencia desleal y con los conflictos de interés declarados. El manual cita una publicación de blog sobre vacunación, sin caso específico, como ejemplo de lo permitido. | Res. 1.649/2025 art. 7º; Código arts. 27 e 28 |
| Número de registro | Obligatorio | El anuncio lleva nombre, profesión y número de inscripción en el CRMV. La publicidad de un establecimiento veterinario lleva el nombre y el número de inscripción del responsable técnico. | Res. 1.649/2025 art. 4º; Código art. 28 I |

**En la práctica, para SEO**

- Las páginas de servicio pueden mostrar el precio de la consulta o de la vacuna, pero no de cirugías o procedimientos que dependen de evaluación, y nunca con descuento.
- El manual pide los datos obligatorios en la página principal de cada perfil y en un lugar destacado del sitio: el responsable técnico con el número del CRMV en el pie lo resuelve.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-veterinarios/>
<!-- END:council-cfmv -->

### COFFITO

<!-- BEGIN:council-coffito -->
**Normas verificadas**

- [Resolução COFFITO 424/2013 (Código de Ética da Fisioterapia)](https://www.coffito.gov.br/nsite/?p=3187): código de ética de la fisioterapia, publicado en el DOU el 01/08/2013. La página del COFFITO muestra el texto con los cambios posteriores.
- [Resolução COFFITO 425/2013 (Código de Ética da Terapia Ocupacional)](https://www.coffito.gov.br/nsite/?p=3188): código de ética de la terapia ocupacional, con las mismas reglas de publicidad de la Res. 424/2013.
- [Resolução COFFITO 532/2021](https://www.coffito.gov.br/nsite/?p=18752): divulgación de imágenes, textos y audios de pacientes, con consentimiento informado previo, publicada en el DOU el 07/07/2021. Cambió los arts. 10, 15, 32, 41 y 46 de los dos códigos.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | Divulgar declaraciones, imágenes, audios o cartas de agradecimiento de pacientes para autopromoción está prohibido, salvo autorización expresa del paciente, con consentimiento informado previo y contenido auténtico. | Res. 424/2013 art. 10 V; Res. 532/2021 arts. 1º a 4º |
| Antes y después | Con condiciones | Las fotos que comparan el cuadro antes y después del tratamiento se permiten con autorización formal previa del paciente, sin identificación, con dignidad e imágenes auténticas, incluso con finalidad comercial. | Res. 424/2013 art. 15 V e parágrafo único |
| Precio y promociones | Con condiciones | Exhibir honorarios fuera del lugar de atención, o divulgarlos de forma incompatible con la dignidad de la profesión o desleal, está prohibido. El código no dice si eso alcanza precios en sitios y redes, y no menciona promociones ni gratuidad. | Res. 424/2013 arts. 9º VI e 40 I |
| Promesa de resultados | Prohibido | Prometer resultados infalibles o terapias sin eficacia comprobada está prohibido, igual que las expresiones sensacionalistas. | Res. 424/2013 arts. 15 III e 46; Res. 532/2021 art. 3º |
| Anuncios pagos y redes | Con condiciones | Los servicios pueden divulgarse en cualquier medio, internet incluida, con exactitud y dignidad. Los anuncios pagos y el impulso no se mencionan. | Res. 424/2013 arts. 46 a 48 e 51 |
| Reseñas en línea | No tratado | Las plataformas de reseñas no se tratan. Republicar una reseña para autopromoción se acerca a la regla de las cartas de agradecimiento (art. 10 V), según la lectura de esta lista. | n/a |
| Sitio y contenido | Con condiciones | Los textos, imágenes y videos con orientación al paciente siguen el código. El anuncio puede listar especialidades reconocidas, titulación stricto sensu, contactos, instalaciones, equipos y métodos de tratamiento. El profesional responde por errores técnicos en artículos y entrevistas. | Res. 424/2013 arts. 15 II, 48, 51 e 52 |
| Número de registro | Obligatorio | Los anuncios, letreros y publicaciones en línea llevan el nombre del profesional, la profesión y el número de inscripción en el CREFITO. Toda imagen, texto o audio publicado lleva también la fecha. | Res. 424/2013 art. 48; Res. 532/2021 art. 4º |

**En la práctica, para SEO**

- Las páginas de tratamiento con fotos de antes y después necesitan el formulario de consentimiento firmado por el paciente. El COFFITO publica un modelo en la página de la Res. 532/2021.
- Los arts. 37 y 39 de los dos códigos fueron derogados en cumplimiento de una decisión del CADE, así que las guías antiguas que los citan están desactualizadas.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-fisioterapeutas/>
<!-- END:council-coffito -->

### CONFEA

<!-- BEGIN:council-confea -->
**Normas verificadas**

- [Código de Ética Profissional (Resolução Confea 1.002/2002)](https://normativos.confea.org.br/Ementas/Visualizar?id=542): código de ética vigente desde el 01/08/2003. Menciona la publicidad solo en el art. 9º III c.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | El código no trata de testimonios. | n/a |
| Antes y después | No tratado | No tratado. El código pide el secreto profesional en interés del cliente, lo que pesa al mostrar obras de clientes. | Código art. 9º III b |
| Precio y promociones | No tratado | Divulgar precios no se trata. El código prohíbe propuestas de honorarios con valores viles o extorsivos. | Código art. 10 III b |
| Promesa de resultados | No tratado | No hay regla sobre promesa de resultados. El código exige información cierta, precisa y objetiva en la publicidad y prohíbe artificios engañosos para conquistar contratos. | Código arts. 9º III c e 10 III c |
| Anuncios pagos y redes | No tratado | Los anuncios pagos y las redes no se tratan. El deber de información cierta en la publicidad vale para cualquier medio. | Código art. 9º III c |
| Reseñas en línea | No tratado | El código no trata de reseñas en línea. | n/a |
| Sitio y contenido | Con condiciones | Divulgar conocimiento científico y tecnológico de la profesión es un deber en el código, con información cierta y objetiva. | Código art. 9º I d e III c |
| Número de registro | No tratado | El código no exige el número de registro en la publicidad. Las exigencias de carteles de obra vienen de la Ley 5.194/1966 y de la Res. Confea 407/1996, que esta lista no verificó. | n/a |

**En la práctica, para SEO**

- El código deja espacio para testimonios, fotos de proyectos y precios, siempre que la información sea correcta. Pida autorización al cliente antes de mostrar su proyecto.
- Aun sin exigencia en el código, mostrar el nombre y el número del CREA en el sitio y los perfiles ayuda a buscadores y clientes a confirmar quién es el responsable.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-engenheiros/>
<!-- END:council-confea -->

### CAU/BR

<!-- BEGIN:council-cau -->
**Normas verificadas**

- [Código de Ética e Disciplina (Resolução CAU/BR 52/2013)](https://transparencia.caubr.gov.br/resolucao52/): código de ética del 06/09/2013, sin marca de derogación en el portal del CAU/BR.
- [Resolução CAU/BR 198/2020, art. 39](https://transparencia.caubr.gov.br/resolucao198/): fiscalización del ejercicio profesional e infracciones, incluso en piezas publicitarias, también en línea.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | El código no trata de testimonios. | n/a |
| Antes y después | No tratado | No tratado. Lo que el código exige al mostrar un proyecto es el crédito correcto de autoría y coautoría. | Código 3.2.9 e 5.2.12 |
| Precio y promociones | No tratado | Divulgar precios no se trata. El código dice que los honorarios se fijan solo cuando se solicita al arquitecto que ofrezca servicios, y prohíbe incentivos a cambio de recomendaciones. Si eso alcanza una tabla de precios en el sitio no fue confirmado. | Código 5.2.2 e 5.2.3 |
| Promesa de resultados | No tratado | No hay regla sobre promesa de resultados. El código exige veracidad al divulgar el trabajo y prohíbe ser representado de modo falso o engañoso. | Código 3.2.3, 3.2.8 e 3.2.9 |
| Anuncios pagos y redes | No tratado | Los anuncios pagos y el impulso no se tratan. El deber de veracidad vale para cualquier forma de divulgación. | Código 3.2.8 |
| Reseñas en línea | No tratado | El código no trata de reseñas en línea. | n/a |
| Sitio y contenido | Con condiciones | Promover la arquitectura es un deber en el código, con información verdadera. Una pieza publicitaria con información que no coincide con el registro de responsabilidad técnica o con las actividades registradas es una infracción. | Código 2.3.5 e 3.2.8; Res. 198/2020 art. 39 XI |
| Número de registro | Obligatorio | Omitir el nombre del arquitecto técnicamente responsable del proyecto, obra o servicio divulgado en una pieza publicitaria, también en línea, es una infracción. El número de registro en la publicidad no fue confirmado como exigencia. | Res. 198/2020 art. 39 XII |

**En la práctica, para SEO**

- Las páginas de portafolio deben nombrar al arquitecto responsable y a los coautores de cada proyecto, lo que también da a buscadores e IA un autor claro para la obra.
- Los servicios listados en el sitio deben coincidir con las actividades registradas en el CAU.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-arquitetos/>
<!-- END:council-cau -->

## Evaluados y dejados fuera

Consejos y normas investigados que no entraron en la lista, o partes de
una norma que no se pudieron confirmar en una fuente oficial, con el
motivo.

<!-- BEGIN:excluded -->
| Consejo o norma | Por qué quedó fuera |
|---|---|
| OAB, Provimento 236/2026 | Apareció en un resultado de búsqueda, pero la página oficial dio error en la verificación. No fue posible ver si afecta la publicidad. |
| CFO, Resolução CFO-SEC-286/2026 | Citada en resultados de búsqueda como regla sobre cursos con pacientes. El texto oficial no se abrió. |
| CFP, Resolução CFP 9/2024 | Norma sobre servicios psicológicos por tecnologías digitales. No se confirmó en el texto oficial si trae reglas de publicidad. |
| CFC, Resolução CFC 803/1996 | Antiguo código de ética del contador, sustituido por la NBC PG 01 el 01/06/2019. Reglas todavía citadas en guías, como la prohibición de precios viles, venían de ella. |
| CFMV, Resolução CFMV 780/2004 | Antigua norma de publicidad de la medicina veterinaria, derogada por la Res. CFMV 1.675/2025. |
| COFFITO, Resolução COFFITO 391/2011 | Norma sobre propaganda en sitios web. No se confirmó en la fuente oficial si sigue vigente. |
| CONFEA, Lei 5.194/1966 e Resolução Confea 407/1996 | Reglas de carteles de obra e identificación del profesional. Los textos no se abrieron en la verificación. |
| CAU/BR, Lei 12.378/2010 art. 14 | Citada como exigencia del nombre de los autores en piezas publicitarias. El texto no se abrió en una fuente oficial. |
| CFF, COFEN, CFBM e CONFEF | Los consejos de farmacia, enfermería, biomedicina y educación física no fueron investigados en esta versión. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿El profesional puede pedir reseñas en Google a sus clientes?**
Ninguna de las normas verificadas lo prohíbe por su nombre. Google
permite pedir a todos los clientes una reseña honesta y prohíbe los
incentivos y el pedido solo a clientes satisfechos. Las reglas del
consejo sobre testimonios, identificación de pacientes y captación de
clientes siguen valiendo para la forma del pedido y para lo que se
republica en el sitio.

**¿"No tratado" es lo mismo que permitido?**
No. Significa que la norma no habla del tema. Las reglas generales del
consejo (veracidad, dignidad, sin competencia desleal), el Código de
Defensa del Consumidor y las políticas de la plataforma siguen vigentes,
y el consejo regional puede tener su propia lectura.

**¿Estas reglas valen para la agencia que hace los anuncios?**
Las normas obligan al profesional, que sigue siendo responsable de lo que
se publica en su nombre, aunque lo produzca una agencia o un freelancer.
Varias normas lo dicen de forma expresa.

**¿Puedo usar esta lista con mis clientes?**
Sí, también comercialmente, siempre que cite la fuente (CC BY 4.0).

## Limitaciones

- Esto no es asesoría jurídica y no reemplaza la lectura de la norma ni
  la consulta al consejo.
- Cada norma se leyó en una fuente oficial (sitio del consejo o su
  sistema de normas) en la fecha de la verificación. Las normas cambian,
  y algunos consejos tenían revisiones en curso: la OAB (Provimento
  205/2021), el CFO (capítulo de publicidad) y el CFN (código nuevo
  publicado en 2026).
- Los consejos regionales (CRM, CRO, CRP y los demás) pueden publicar sus
  propias reglas, dictámenes e interpretaciones, que esta lista no cubre.
- Las notas son resúmenes. El artículo citado en cada fila es la
  referencia.
- Cuando la norma no dice nada, la lista lo indica. La relación entre un
  tema no tratado y una regla cercana se marca como lectura de esta lista.
- La lista no cubre todas las profesiones reguladas. Farmacia (CFF),
  enfermería (COFEN), biomedicina (CFBM) y educación física (CONFEF),
  entre otras, no están en esta versión.

## Método

1. La norma vigente de cada consejo se buscó y se leyó en una fuente
   oficial: el sitio del consejo, su sistema de normas o un PDF publicado
   por él. Los blogs y los sitios de agencias sirvieron solo para
   encontrar el número de la norma, nunca como fuente de la regla.
2. En cada tema, el texto de la norma se clasificó como permitido, con
   condiciones, prohibido, no tratado u obligatorio, con el artículo.
3. Lo que no se pudo abrir en una fuente oficial quedó fuera o se
   escribió con lenguaje cauteloso, y aparece en
   [Evaluados y dejados fuera](#evaluados-y-dejados-fuera).
4. Las notas prácticas de SEO son la lectura del autor sobre la norma
   aplicada al sitio, los anuncios, el Perfil de Empresa y el contenido.

Última verificación: 2026-12-18.

## Formatos de los archivos

| Archivo | Qué contiene |
|---|---|
| [`data/regras.json`](data/regras.json) | Fuente única de la lista: temas, consejos, normas, reglas, notas de SEO y lo que quedó fuera, en portugués, inglés y español |
| [`data/regras.csv`](data/regras.csv) | Una fila por consejo y tema, generada a partir del JSON, para hojas de cálculo |
| [`data/normas.csv`](data/normas.csv) | Una fila por norma, con el enlace oficial |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera los CSV y las tablas de los tres README. Solo biblioteca estándar de Python |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si los CSV o los README están desactualizados.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): la lista hermana para los sectores regulados (ANVISA, CONAR, bebidas alcohólicas, tabaco, apuestas, CVM, Banco Central, SUSEP y ANS), con los mismos temas y la misma tabla.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios brasileños para SEO local y citas NAP, con los registros oficiales de los consejos profesionales.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas de JSON-LD para empresas de servicios brasileñas: clínicas, derecho, contabilidad, inmobiliarias y más.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorías del Perfil de Empresa de Google en inglés, portugués y español.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios web, cada ítem con fuente primaria.

## Cómo contribuir

Las correcciones, las normas nuevas, los cambios publicados por un
consejo y las sugerencias de consejos para incluir son bienvenidos. Vea
[CONTRIBUTING.md](CONTRIBUTING.md) para los criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Las normas pertenecen a los consejos que
las publican.
