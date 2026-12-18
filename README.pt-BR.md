[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# publicidade-profissoes-regulamentadas

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/actions/workflows/validate.yml)

Lista curada das **regras de publicidade dos conselhos profissionais
brasileiros** aplicadas a SEO, site, Perfil da Empresa no Google,
avaliações online, conteúdo e redes sociais. Para cada conselho (OAB,
CFM, CFO, CFP, CFN, CFC, COFECI, CFMV, COFFITO, CONFEA e CAU/BR), traz a
norma em vigor com link para o texto oficial, o que ela diz sobre
depoimentos, antes e depois, preço, promessa de resultado, anúncio pago,
avaliações online, conteúdo e número de registro, o artigo que sustenta
cada resposta, notas práticas para SEO e a data da conferência.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Isto não é consultoria jurídica.** É um resumo das normas, feito para
> o trabalho de marketing ficar dentro delas. Leia a própria norma antes
> de publicar algo perto de um limite e, na dúvida, consulte o conselho
> regional ou um advogado.

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada das regras de publicidade dos conselhos profissionais brasileiros, lidas para SEO, site, Perfil da Empresa no Google, avaliações, conteúdo e redes |
| Para quem | Profissionais de SEO, agências, redatores e profissionais que divulgam um serviço regulamentado no Brasil |
| Problema que resolve | Saber, antes de uma página, anúncio ou post ir ao ar, o que o conselho permite em depoimento, antes e depois, preço, promessa, anúncio pago, avaliações, conteúdo e identificação |
| O que inclui | 11 conselhos, 8 temas em cada, com situação, artigo e nota em português, inglês e espanhol, as normas em vigor com link oficial, notas práticas de SEO e o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Busca do Google, Google Ads, Perfil da Empresa no Google, avaliações do Google Maps, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitações | Normas mudam e os conselhos regionais as interpretam. Não é consultoria jurídica. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte, que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `oab` ou `cfm` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Regras por conselho](#regras-por-conselho)
- [Como ler a tabela](#como-ler-a-tabela)
- [Normas em vigor](#normas-em-vigor)
- [Regras que valem para toda profissão](#regras-que-valem-para-toda-profissão)
- [Por onde começar](#por-onde-começar)
- [Conselhos](#conselhos)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos dos arquivos](#formatos-dos-arquivos)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Regras por conselho

<!-- BEGIN:matrix -->
| Conselho | Depoimentos | Antes e depois | Preço e promoção | Promessa de resultado | Anúncio pago e redes | Avaliações online | Site e conteúdo | Número de registro |
|---|---|---|---|---|---|---|---|---|
| [OAB](#oab) | Vedado | Vedado | Vedado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [CFM](#cfm) | Com condições | Com condições | Com condições | Vedado | Permitido | Não tratado | Com condições | Obrigatório |
| [CFO](#cfo) | Não tratado | Com condições | Vedado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [CFP](#cfp) | Com condições | Vedado | Vedado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [CFN](#cfn) | Não tratado | Vedado | Vedado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [CFC](#cfc) | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Não tratado | Com condições | Obrigatório |
| [COFECI](#cofeci) | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Não tratado | Não tratado | Obrigatório |
| [CFMV](#cfmv) | Com condições | Com condições | Com condições | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [COFFITO](#coffito) | Com condições | Com condições | Com condições | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [CONFEA](#confea) | Não tratado | Não tratado | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Não tratado |
| [CAU/BR](#caubr) | Não tratado | Não tratado | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Obrigatório |
<!-- END:matrix -->

## Como ler a tabela

- **Permitido.** A norma permite, dentro dos limites gerais dela.
- **Com condições.** A norma permite só em certas condições, descritas na
  seção do conselho.
- **Vedado.** A norma proíbe, pelo nome ou por uma regra que alcança o
  tema. A seção diz qual.
- **Não tratado.** A norma não fala do tema. Isso não é permissão: as
  regras gerais do conselho, o Código de Defesa do Consumidor e as
  políticas da plataforma continuam valendo.
- **Obrigatório.** A norma exige em toda peça publicitária.

Os temas são: depoimentos de clientes ou pacientes, imagens de antes e
depois, preço e promoção (inclusive gratuidade e desconto), promessa ou
garantia de resultado, anúncio pago e redes sociais, avaliações online
(Google e plataformas parecidas), site e conteúdo (blog, artigo, post
educativo) e o número de registro na publicidade.

## Normas em vigor

<!-- BEGIN:norms -->
| Conselho | Profissão | Normas em vigor | Conferido em |
|---|---|---|---|
| OAB | Advocacia | [Provimento CFOAB 205/2021](https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021); [Código de Ética e Disciplina (Resolução CFOAB 02/2015), arts. 39 a 47-A](https://www.oab.org.br/leisnormas/legislacao/resolucoes/02-2015) | 2026-12-18 |
| CFM | Medicina | [Resolução CFM 2.336/2023](https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf); [Manual de Publicidade Médica (Codame)](https://publicidademedica.cfm.org.br/) | 2026-12-18 |
| CFO | Odontologia | [Código de Ética Odontológica (Resolução CFO-118/2012), arts. 41 a 49](https://website.cfo.org.br/wp-content/uploads/2018/03/codigo_etica.pdf); [Resolução CFO-196/2019](https://website.cfo.org.br/wp-content/uploads/2019/01/Resolu%c3%a7%c3%a3o-CFO-196-2019.pdf); [Resolução CFO-SEC-271/2025](https://sistemas.cfo.org.br/visualizar/atos/RESOLU%C3%87%C3%83O/SEC/2025/271) | 2026-12-18 |
| CFP | Psicologia | [Código de Ética Profissional do Psicólogo (Resolução CFP 010/2005)](https://site.cfp.org.br/wp-content/uploads/2012/07/codigo-de-etica-psicologia-1.pdf); [Nota Técnica CFP 1/2022](https://site.cfp.org.br/wp-content/uploads/2022/06/SEI_CFP-0612475-Nota-Tecnica.pdf) | 2026-12-18 |
| CFN | Nutrição | [Código de Ética e de Conduta do Nutricionista (Resolução CFN 599/2018)](https://cfn.org.br/wp-content/uploads/resolucoes/Res_599_2018.html); [Resolução CFN 856/2026 (novo código, ainda sem vigência)](https://sisnormas.cfn.org.br/viewPage.html?id=856) | 2026-12-18 |
| CFC | Contabilidade | [Código de Ética Profissional do Contador (NBC PG 01)](https://cfc.org.br/tecnica/codigo-de-etica-profissional/) | 2026-12-18 |
| COFECI | Corretagem de imóveis | [Código de Ética Profissional (Resolução COFECI 326/1992)](https://intranet.cofeci.gov.br/resolucaovirtual/pdf/livrodigital.pdf); [Resolução COFECI 1.065/2007](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_1065_07_nova.pdf); [Resolução COFECI 458/1995](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_0458_95_nova.pdf) | 2026-12-18 |
| CFMV | Medicina veterinária e zootecnia | [Resolução CFMV 1.649/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1649.pdf); [Resolução CFMV 1.675/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1675.pdf); [Código de Ética do Médico Veterinário (Resolução CFMV 1.138/2016)](https://manual.cfmv.gov.br/arquivos/resolucao/1138.pdf) | 2026-12-18 |
| COFFITO | Fisioterapia e terapia ocupacional | [Resolução COFFITO 424/2013 (Código de Ética da Fisioterapia)](https://www.coffito.gov.br/nsite/?p=3187); [Resolução COFFITO 425/2013 (Código de Ética da Terapia Ocupacional)](https://www.coffito.gov.br/nsite/?p=3188); [Resolução COFFITO 532/2021](https://www.coffito.gov.br/nsite/?p=18752) | 2026-12-18 |
| CONFEA | Engenharia e agronomia | [Código de Ética Profissional (Resolução Confea 1.002/2002)](https://normativos.confea.org.br/Ementas/Visualizar?id=542) | 2026-12-18 |
| CAU/BR | Arquitetura e urbanismo | [Código de Ética e Disciplina (Resolução CAU/BR 52/2013)](https://transparencia.caubr.gov.br/resolucao52/); [Resolução CAU/BR 198/2020, art. 39](https://transparencia.caubr.gov.br/resolucao198/) | 2026-12-18 |
<!-- END:norms -->

## Regras que valem para toda profissão

A norma do conselho é uma camada. Estas valem por cima dela, para toda
profissão da lista:

- **Avaliações no Google.** A
  [política de conteúdo proibido e restrito do Google Maps](https://support.google.com/contributionpolicy/answer/7400114)
  não permite oferecer incentivo (pagamento, desconto, brinde ou serviço)
  em troca de avaliação, desestimular avaliação negativa nem pedir
  avaliação só a clientes satisfeitos. Pedir a todos os clientes uma
  avaliação sincera está dentro da política do Google; o que o conselho
  diz está em cada seção abaixo.
- **Defesa do consumidor.** O Código de Defesa do Consumidor
  ([Lei 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm))
  proíbe a publicidade enganosa e a abusiva em qualquer negócio (art. 37).
- **Dados pessoais.** Foto, detalhe de caso e dado de saúde de cliente ou
  paciente são dados pessoais pela
  [LGPD (Lei 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm),
  e dado de saúde é dado pessoal sensível. Mesmo quando o conselho permite
  a imagem, o consentimento por escrito continua necessário.

## Por onde começar

1. Ache o conselho da profissão [na tabela](#regras-por-conselho) e abra a
   norma linkada na seção dele.
2. Coloque a identificação que a norma exige (nome, número de registro,
   especialidade quando registrada) no rodapé do site, na página sobre e
   na página principal de cada perfil. Os mesmos dados em todo lugar
   também ajudam buscadores e IAs a ligar o profissional à entidade certa.
3. Revise title, H1, meta description e o nome e as postagens do Perfil
   da Empresa: especialidade, preço, promoção e promessa costumam
   aparecer ali primeiro.
4. Confira galerias de antes e depois, blocos de depoimento e widgets de
   avaliação contra as regras do conselho sobre depoimento e imagem.
5. Confira o texto dos anúncios e dos posts impulsionados contra as
   regras de anúncio pago e de preço.
6. Anote a data em que conferiu a norma. Os conselhos revisam as regras,
   e vários tinham revisão em andamento quando esta lista foi feita.

## Conselhos

### OAB

<!-- BEGIN:council-oab -->
**Normas conferidas**

- [Provimento CFOAB 205/2021](https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021): publicidade e informação da advocacia, publicado em 21/07/2021 e em vigor 30 dias depois, no lugar do Provimento 94/2000. A OAB anunciou uma revisão em dezembro de 2025, sem texto novo publicado na data da conferência.
- [Código de Ética e Disciplina (Resolução CFOAB 02/2015), arts. 39 a 47-A](https://www.oab.org.br/leisnormas/legislacao/resolucoes/02-2015): capítulo da publicidade profissional do código de ética da OAB, aplicado junto com o Provimento.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Vedado | A palavra depoimento não aparece na norma, mas ela veda mencionar casos concretos, resultados obtidos e listas de clientes, que é o que um depoimento de cliente costuma trazer. | Prov. 205/2021 arts. 4º §2º, 5º §3º e 6º; CED art. 42 IV |
| Antes e depois | Vedado | Não é tema da advocacia em si. O equivalente, mostrar o resultado de um caso ou uma decisão obtida, é vedado. | Prov. 205/2021 arts. 4º §2º, 5º §3º e 6º |
| Preço e promoção | Vedado | Nenhuma referência, direta ou indireta, a honorários, forma de pagamento, gratuidade, descontos ou redução de preço como forma de captar clientes. | Prov. 205/2021 art. 3º I; CED art. 39 |
| Promessa de resultado | Vedado | Prometer resultado é vedado, assim como expressões persuasivas, autoengrandecimento e comparação com outros advogados. | Prov. 205/2021 arts. 3º II e IV e 6º |
| Anúncio pago e redes | Com condições | Anúncio pago é permitido sem mercantilização. O anexo permite comprar palavra-chave, como no Google Ads, quando o anúncio responde a uma busca iniciada pelo potencial cliente e as palavras são éticas, e permite impulsionar post que não ofereça serviço jurídico. Anúncio ostensivo em plataforma de vídeo e pagar para aparecer em ranking ou prêmio são vedados. | Prov. 205/2021 arts. 4º e 5º e Anexo Único |
| Avaliações online | Não tratado | Nem o Provimento nem o código falam de avaliações online. As regras mais próximas são as vedações de captação, de menção a resultado e de lista de clientes (CED art. 42 IV). Essa ligação é leitura desta lista, não texto da norma. | n/a |
| Site e conteúdo | Com condições | O marketing de conteúdo jurídico está previsto na norma e é permitido quando técnico, informativo e sóbrio, sem incitar o litígio ou a contratação. Artigo na imprensa ou na internet não leva endereço nem telefone; e-mail, site e redes podem aparecer como informação. | Prov. 205/2021 arts. 2º II e V, 3º §1º e 4º; CED arts. 40 V, 41 e 46 |
| Número de registro | Obrigatório | A publicidade traz o nome do advogado ou da sociedade e o número de inscrição na OAB. Especialidade só com título certificado ou notória especialização, e todo título precisa ser verdadeiro e comprovável. | CED art. 44; Prov. 205/2021 arts. 3º III e 4º §1º |

**Na prática, para SEO**

- Anúncio de busca por palavra-chave é o canal pago que o anexo cita como permitido. Escolha palavras ligadas à dúvida jurídica, nunca a honorário ou consulta grátis.
- Páginas de área de atuação e artigos funcionam como marketing de conteúdo: explicar o direito e o procedimento, sem chamada para contratar, honorário ou resultado de caso.
- No Perfil da Empresa no Google, mantenha as postagens sóbrias e sem oferta. Ao responder uma avaliação, não confirme detalhes do caso, por causa do sigilo profissional.
- Sites de ranking e prêmio que cobram pela vaga são vedados pelo art. 5º §1º, o que também os tira da lista de táticas de link building.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-advogados/>
<!-- END:council-oab -->

### CFM

<!-- BEGIN:council-cfm -->
**Normas conferidas**

- [Resolução CFM 2.336/2023](https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf): publicidade e propaganda médicas, assinada em 13/07/2023, publicada no DOU em 13/09/2023 e em vigor 180 dias depois da publicação, no lugar das Resoluções 1.974/2011, 2.126/2015 e 2.133/2015.
- [Manual de Publicidade Médica (Codame)](https://publicidademedica.cfm.org.br/): resolução comentada e guia prático do CFM. O art. 2º da resolução obriga o médico a seguir o manual.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Depoimentos e autorretratos repostados de pacientes precisam ser sóbrios, sem adjetivos que denotem superioridade ou promessa de resultado. O post de paciente repostado passa a ser publicação do médico, e o manual trata como reiterado repostar elogios mais de duas vezes por semestre. | Res. 2.336/2023 arts. 8º §§3º e 4º e 14 II g; Manual, cap. 7 |
| Antes e depois | Com condições | Permitido só com finalidade educativa: texto sobre indicações e complicações, imagens que incluam evoluções satisfatórias e insatisfatórias, sem identificar o paciente e sem edição ou melhoramento das imagens. | Res. 2.336/2023 art. 14 II |
| Preço e promoção | Com condições | O valor da consulta e as formas de pagamento podem ser divulgados, e descontos podem ser anunciados em campanha promocional, sem venda casada nem premiação. Anunciar serviço gratuito em consultório privado é concorrência desleal. | Res. 2.336/2023 arts. 9º VI a VIII e 11 §4º c |
| Promessa de resultado | Vedado | Garantir, prometer ou insinuar bons resultados do tratamento é vedado, assim como imagens que induzam à percepção de resultado garantido. | Res. 2.336/2023 art. 11 XII |
| Anúncio pago e redes | Permitido | Comprar espaço em qualquer veículo e fazer publicidade nas redes próprias para formar clientela são permitidos, dentro dos limites de conteúdo do art. 11. A norma não cita Google Ads nem Meta Ads pelo nome. | Res. 2.336/2023 arts. 8º e 13 II e III |
| Avaliações online | Não tratado | A resolução não fala de plataformas de avaliação. As regras mais próximas são as de elogio e reposte de pacientes (art. 8º §§3º e 4º). | n/a |
| Site e conteúdo | Com condições | Site e blog contam como redes próprias do médico, e o conteúdo acadêmico ou educativo é permitido, com identificação na página principal. Entrevista e artigo em veículo de terceiros não levam endereço nem telefone. | Res. 2.336/2023 arts. 6º, 8º §1º, 10 e 13 III |
| Número de registro | Obrigatório | Toda peça traz o nome, o CRM com a palavra MÉDICO e, quando registrada, a especialidade seguida do RQE. Médico com pós-graduação lato sensu sem RQE escreve NÃO ESPECIALISTA depois dela. | Res. 2.336/2023 arts. 4º, 11 I e 13 §1º |

**Na prática, para SEO**

- A palavra especialista no title, no H1 ou no nome do Perfil da Empresa exige RQE. Sem ele, a norma também veda dizer que trata órgãos ou doenças específicos (art. 11 I).
- Coloque nome, CRM e RQE no rodapé do site e na página principal de cada perfil, o que também ajuda os buscadores a confirmar a entidade profissional.
- Página de tratamento com antes e depois precisa dos elementos educativos do art. 14. Listas como melhor médico ou médico do ano são vedadas (art. 11 XIII).

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-medicos/>
<!-- END:council-cfm -->

### CFO

<!-- BEGIN:council-cfo -->
**Normas conferidas**

- [Código de Ética Odontológica (Resolução CFO-118/2012), arts. 41 a 49](https://website.cfo.org.br/wp-content/uploads/2018/03/codigo_etica.pdf): capítulo da publicidade do código de ética, em vigor desde 01/01/2013. O PDF no site do CFO não traz as alterações de 2025.
- [Resolução CFO-196/2019](https://website.cfo.org.br/wp-content/uploads/2019/01/Resolu%c3%a7%c3%a3o-CFO-196-2019.pdf): autoriza selfies e imagens de diagnóstico e de conclusão do tratamento, com consentimento livre e esclarecido do paciente.
- [Resolução CFO-SEC-271/2025](https://sistemas.cfo.org.br/visualizar/atos/RESOLU%C3%87%C3%83O/SEC/2025/271): alterações no código depois de uma decisão do CADE, de 18/06/2025: tirou cartão de desconto, mala direta pela internet e sites de compra coletiva das vedações do art. 44 XIV e revogou o art. 32 XIII.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Depoimento não é citado. O código veda identificar o paciente, salvo com consentimento livre e esclarecido e nunca para autopromoção, e veda divulgar resultado clínico em veículo de comunicação de massa. | CEO art. 44 V e VI; Res. 196/2019 art. 2º §1º |
| Antes e depois | Com condições | O código veda imagens e expressões de antes e depois. A Res. 196/2019 passou a permitir imagens de diagnóstico e de conclusão do tratamento com consentimento, mas não do procedimento em si. As normas conferidas não conciliam os dois textos; consulte o CRO antes de usar a expressão antes e depois. | CEO art. 44 I e XII; Res. 196/2019 arts. 2º e 3º |
| Preço e promoção | Vedado | Preço, serviço gratuito e modalidade de pagamento na publicidade seguem vedados, porque o art. 44 I não mudou em 2025. A Res. 271/2025 tirou só as vedações de cartão de desconto. Sorteio, premiação e vale-presente continuam vedados. | CEO arts. 20 VIII e X e 44 I e IX |
| Promessa de resultado | Vedado | Prometer resultado é vedado, junto com sensacionalismo, autopromoção e técnicas sem comprovação científica. | Res. 196/2019 art. 2º §1º; CEO art. 44 I, III e VII |
| Anúncio pago e redes | Com condições | A publicidade pode ser feita em qualquer meio, desde que o código seja seguido. Anúncio pago e impulsionamento não são citados. Telemarketing ativo, caixa de som e plaqueteiro são vedados. | CEO arts. 42 e 44 XIV |
| Avaliações online | Não tratado | O código e a Res. 196/2019 não falam de avaliações online. Identificar paciente só com consentimento (art. 44 VI) é a regra mais próxima, na leitura desta lista. | n/a |
| Site e conteúdo | Com condições | Permitido com identificação. A participação na mídia deve só esclarecer a coletividade, sem consulta, diagnóstico ou resultado clínico, e entrevista ou palestra não anuncia endereço, e-mail nem telefone. | CEO arts. 42, 43, 44 V e 47 |
| Número de registro | Obrigatório | Nome, número de inscrição e a profissão em toda peça. Especialidade só quando registrada no conselho, e a clínica só cita especialidade se tiver profissional inscrito nela. | CEO arts. 43 e 44 II; Res. 196/2019 art. 4º |

**Na prática, para SEO**

- Página de implante, ortodontia e outras especialidades precisa de um dentista inscrito naquela especialidade na equipe.
- Deixe preço e a palavra promoção fora do title, da meta description, dos anúncios e das postagens do Perfil da Empresa.
- O CFO criou em 2025 um grupo para revisar o capítulo de publicidade (Decisão CFO 05/2025). Confira a norma de novo antes de uma campanha.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-dentistas/>
<!-- END:council-cfo -->

### CFP

<!-- BEGIN:council-cfp -->
**Normas conferidas**

- [Código de Ética Profissional do Psicólogo (Resolução CFP 010/2005)](https://site.cfp.org.br/wp-content/uploads/2012/07/codigo-de-etica-psicologia-1.pdf): código de ética em vigor desde 27/08/2005. O art. 20 trata da publicidade.
- [Nota Técnica CFP 1/2022](https://site.cfp.org.br/wp-content/uploads/2022/06/SEI_CFP-0612475-Nota-Tecnica.pdf): orientação oficial sobre uso profissional das redes sociais e publicidade, de 21/06/2022. É nota técnica, não resolução.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | A nota técnica diz que a psicóloga não usa depoimentos nem fotos de pessoas atendidas. Com consentimento expresso por escrito é permitido, mas não recomendado. O código veda apresentar resultados de forma a expor pessoas. | Nota Técnica 1/2022; CEPP arts. 2º q e 9º |
| Antes e depois | Vedado | Não é citado com esse nome. Expor a pessoa atendida e prever resultado são vedados, o que alcança o conteúdo de antes e depois. | CEPP arts. 2º q, 9º e 20 e |
| Preço e promoção | Vedado | O preço não pode ser usado como propaganda. A nota técnica também afasta preço social, desconto, pacote promocional, cupom e sorteio. Convênio com instituição pode ser divulgado. | CEPP art. 20 d; Nota Técnica 1/2022 |
| Promessa de resultado | Vedado | Nada de previsão taxativa de resultado nem de divulgação sensacionalista. | CEPP art. 20 e e h |
| Anúncio pago e redes | Com condições | A publicidade por qualquer meio é permitida dentro do art. 20. O impulsionamento pago não é citado. Quando uma empresa de marketing cuida do perfil, a responsabilidade continua da psicóloga. | CEPP art. 20; Nota Técnica 1/2022 |
| Avaliações online | Não tratado | Avaliações publicadas por terceiros em plataformas não são tratadas. Republicá-las no site ou em posts funciona como depoimento, que a nota técnica desaconselha, na leitura desta lista. | n/a |
| Site e conteúdo | Com condições | Conteúdo que difunde conhecimento sobre a profissão é incentivado, só com técnicas reconhecidas. Instrumentos e técnicas privativos da profissão não podem ser divulgados a leigos. | CEPP arts. 18, 19 e 20 c |
| Número de registro | Obrigatório | Nome completo, o CRP e o número de registro em toda divulgação, e só títulos que a psicóloga possua. Apelido ou logomarca são permitidos quando ligados a esses dados. | CEPP art. 20 a e b; Nota Técnica 1/2022 |

**Na prática, para SEO**

- Deixe expressões como atendimento com desconto, valor acessível e pacote fora de títulos, anúncios e postagens do Perfil da Empresa.
- Páginas por abordagem ou demanda (TCC, ansiedade, casal) funcionam como informação. Evite promessas como superar a ansiedade em um número certo de sessões.
- Mostre nome completo e CRP em todas as páginas e perfis, do mesmo jeito em todos, o que também mantém a entidade profissional consistente para os buscadores.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-psicologos/>
<!-- END:council-cfp -->

### CFN

<!-- BEGIN:council-cfn -->
**Normas conferidas**

- [Código de Ética e de Conduta do Nutricionista (Resolução CFN 599/2018)](https://cfn.org.br/wp-content/uploads/resolucoes/Res_599_2018.html): código de ética em vigor na data da conferência. O capítulo IV, arts. 53 a 58, trata dos meios de comunicação e das redes sociais.
- [Resolução CFN 856/2026 (novo código, ainda sem vigência)](https://sisnormas.cfn.org.br/viewPage.html?id=856): código novo publicado no DOU em 28/04/2026, que revoga a Res. 599/2018. A Res. CFN 858/2026 adiou a vigência para 23/01/2027, e o texto ainda pode mudar depois da consulta pública.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Depoimento não é citado. Dados de pesquisa podem ser divulgados com autorização por escrito dos pesquisados, e imagem corporal que atribua resultado é vedada mesmo com autorização. | Res. 599/2018 arts. 54 e 58 |
| Antes e depois | Vedado | Divulgar imagem corporal de si ou de terceiros atribuindo resultado a produto, técnica ou protocolo é vedado, mesmo com autorização por escrito. A exceção são eventos e publicações científicas. O código novo mantém a vedação e a estende a exames, gráficos e imagens geradas por IA (Res. 856/2026 art. 69). | Res. 599/2018 art. 58 |
| Preço e promoção | Vedado | Usar o valor dos honorários, promoções e sorteios como publicidade é vedado. A partir de 23/01/2027, o código novo permite divulgar preço sem termos que iludam e mantém vedadas ofertas, promoções e sorteios (Res. 856/2026 art. 68). | Res. 599/2018 art. 57 |
| Promessa de resultado | Vedado | Mensagem enganosa ou sensacionalista e alegação de exclusividade ou de garantia de resultado são vedadas. Orientação específica precisa informar que os resultados podem não ocorrer da mesma forma para todos. | Res. 599/2018 arts. 55 e 56 |
| Anúncio pago e redes | Com condições | Redes sociais, aplicativos e mídias digitais estão no capítulo, com o profissional integralmente responsável pela informação. Impulsionamento pago não é citado. Associar a própria imagem para divulgar marca de alimento, suplemento ou equipamento é vedado. | Res. 599/2018 arts. 53 a 58 e 60 |
| Avaliações online | Não tratado | Nem o código em vigor nem o código novo falam de avaliações online. | n/a |
| Site e conteúdo | Com condições | Qualificação, técnicas, protocolos e benefícios da alimentação podem ser divulgados. O objetivo principal precisa ser a promoção da saúde e a educação alimentar, com respaldo técnico e científico. | Res. 599/2018 arts. 54 e 55 |
| Número de registro | Obrigatório | O código em vigor exige nome, profissão e número do CRN no exercício profissional. O código novo cita expressamente os meios físicos e virtuais. | Res. 599/2018 art. 21; Res. 856/2026 art. 24 |

**Na prática, para SEO**

- Página de resultados e galeria de antes e depois ficam de fora para nutricionista, no código em vigor e no novo. Explique o método e o acompanhamento no lugar delas.
- Receitas e conteúdos que mostram marca de produto pedem cuidado: divulgar marca é vedado, e usar embalagem em educação alimentar exige mais de uma marca (art. 59).
- Planeje uma revisão do site para 23/01/2027, quando o código novo deve entrar em vigor, principalmente se a ideia for publicar preço.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-nutricionistas/>
<!-- END:council-cfn -->

### CFC

<!-- BEGIN:council-cfc -->
**Normas conferidas**

- [Código de Ética Profissional do Contador (NBC PG 01)](https://cfc.org.br/tecnica/codigo-de-etica-profissional/): código de ética de 07/02/2019, publicado no DOU em 14/02/2019 e em vigor desde 01/06/2019, no lugar da Res. CFC 803/1996. Os itens 11 a 15 tratam do valor e da publicidade dos serviços.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Depoimento não é citado. Valem os limites gerais do item 15: sem afirmação desproporcional e sem ação comercial que iluda. | NBC PG 01 item 15 |
| Antes e depois | Não tratado | Não tratado e não é tema da profissão em si. | n/a |
| Preço e promoção | Não tratado | Divulgar preço não é tratado. A publicidade não pode mercantilizar o serviço (item 11) nem usar ação comercial que iluda (item 15). A vedação de preço aviltado que guias ainda citam vinha da Res. 803/1996, revogada em 2019. | NBC PG 01 itens 11 e 15 |
| Promessa de resultado | Não tratado | Promessa de resultado não é citada. Afirmação desproporcional sobre serviços, capacitação ou experiência é vedada. | NBC PG 01 item 15 a |
| Anúncio pago e redes | Com condições | A publicidade deve ser informativa, moderada e discreta, de natureza técnica e científica, e o profissional guarda os dados que sustentam a mensagem. Anúncio pago e redes não são citados. Valem o Código de Defesa do Consumidor e as regras de concorrência desleal. | NBC PG 01 itens 11 a 14 |
| Avaliações online | Não tratado | O código não trata de avaliações online. | n/a |
| Site e conteúdo | Com condições | Conteúdo informativo e técnico está dentro do código. Comparação que deprecie outros profissionais é vedada. | NBC PG 01 itens 11 a 13 e 15 b |
| Número de registro | Obrigatório | O código pede o número de registro no CRC em todo anúncio. Este item foi lido em cópia do texto publicado, não na página do CFC conferida; confirme lá. | NBC PG 01 item 4 r |

**Na prática, para SEO**

- O código deixa espaço para página de serviço com preço, desde que o tom seja informativo e nada iluda. Evite superlativos como a melhor contabilidade em títulos e anúncios.
- Guias que citam preço aviltado ou vedação de captar clientela se baseiam na Res. 803/1996, que não está mais em vigor.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-contadores/>
<!-- END:council-cfc -->

### COFECI

<!-- BEGIN:council-cofeci -->
**Normas conferidas**

- [Código de Ética Profissional (Resolução COFECI 326/1992)](https://intranet.cofeci.gov.br/resolucaovirtual/pdf/livrodigital.pdf): código de ética dos corretores de imóveis, publicado no DOU em 08/07/1992, lido na compilação oficial do COFECI.
- [Resolução COFECI 1.065/2007](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_1065_07_nova.pdf): nome e número do CRECI na publicidade, publicada no DOU em 24/10/2007, com o art. 2º alterado pela Res. 1.402/2017.
- [Resolução COFECI 458/1995](https://intranet.cofeci.gov.br/arquivos/legislacao/resolucao_0458_95_nova.pdf): anúncio de imóveis, com redação da Res. 1.404/2018: só o corretor com contrato escrito de intermediação pode anunciar o imóvel.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | As normas conferidas não tratam de depoimentos. | n/a |
| Antes e depois | Não tratado | Não tratado e não é tema da profissão em si. | n/a |
| Preço e promoção | Não tratado | As normas conferidas não tratam de divulgar comissão ou preço. As tabelas de honorários são assunto de cada CRECI e não foram conferidas. | n/a |
| Promessa de resultado | Não tratado | Promessa de resultado não é citada. Anunciar capciosamente e praticar concorrência desleal com colegas são vedados. | Código art. 6º X e XVII |
| Anúncio pago e redes | Com condições | O imóvel só pode ser anunciado por corretor com contrato escrito de intermediação, com o número do CRECI no anúncio. Anúncio pago e redes não são citados; a regra de identificação vale para qualquer tipo de divulgação. | Res. 458/1995; Res. 1.065/2007 art. 7º |
| Avaliações online | Não tratado | As normas conferidas não tratam de avaliações online. | n/a |
| Site e conteúdo | Não tratado | Site e conteúdo não são tratados, salvo a identificação exigida em qualquer divulgação. | n/a |
| Número de registro | Obrigatório | Toda divulgação traz o nome seguido do número do CRECI, com tamanho mínimo de 25% do nome, e a letra J para pessoa jurídica. Na mídia falada o número é dito. Nome de fantasia exige registro prévio no CRECI. | Res. 1.065/2007 arts. 2º, 5º e 7º |

**Na prática, para SEO**

- Página de imóvel, anúncio em portal e anúncio pago precisam do número do CRECI, e só entram imóveis com contrato escrito de intermediação.
- Use o mesmo nome e número do CRECI no site, no Perfil da Empresa e nos portais, o que também mantém a entidade da empresa consistente para os buscadores.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-imobiliarias/>
<!-- END:council-cofeci -->

### CFMV

<!-- BEGIN:council-cfmv -->
**Normas conferidas**

- [Resolução CFMV 1.649/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1649.pdf): propaganda e publicidade na medicina veterinária e na zootecnia, de 13/06/2025, publicada no DOU em 18/06/2025 e em vigor 120 dias depois.
- [Resolução CFMV 1.675/2025](https://manual.cfmv.gov.br/arquivos/resolucao/1675.pdf): de 03/11/2025: nova redação do art. 14 do código de ética, vedação de divulgar desconto promocional e revogação da antiga norma de publicidade, a Res. 780/2004.
- [Código de Ética do Médico Veterinário (Resolução CFMV 1.138/2016)](https://manual.cfmv.gov.br/arquivos/resolucao/1138.pdf): código de ética em vigor desde 09/09/2017. O PDF ainda mostra o art. 14 na redação antiga.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Permitido com autorização expressa do tutor, sem promessa de resultado nem sensacionalismo. Post de cliente repostado passa a ser publicação do próprio veterinário. | Res. 1.649/2025 arts. 5º e 6º I e III; Código art. 11 I |
| Antes e depois | Com condições | A resolução não cita o tema. O Manual de Publicidade do CFMV, que é orientativo e não norma, permite com autorização expressa do responsável, caráter educativo, sem imagem chocante e sem promessa de resultado. | Res. 1.649/2025 arts. 6º e 8º; Código art. 11 I; Manual de Publicidade |
| Preço e promoção | Com condições | Valor de cirurgia ou procedimento que exige avaliação prévia do animal é vedado. O manual permite valor de consulta, vacina e exame em termos discretos. Serviço gratuito, valor promocional e desconto são vedados. | Res. 1.649/2025 art. 6º V e VI; Código arts. 13, 14 e 15; Res. 1.267/2019 art. 21 VII |
| Promessa de resultado | Vedado | Participar de publicidade de produto ou serviço que garanta resultado é vedado, assim como tratamento sem comprovação científica. | Res. 1.649/2025 art. 6º III e IV |
| Anúncio pago e redes | Com condições | A resolução vale para publicidade em qualquer meio, redes sociais incluídas, com todas as vedações e a identificação do art. 4º. Anúncio pago e impulsionamento não são citados. | Res. 1.649/2025 arts. 2º VIII e IX, 4º e 5º |
| Avaliações online | Não tratado | Plataformas de avaliação não são tratadas. Repostar elogio ou crítica faz dele publicação do próprio veterinário (art. 5º). | n/a |
| Site e conteúdo | Com condições | Artigos e informações são permitidos em termos elevados e discretos, sem concorrência desleal e com conflito de interesse declarado. O manual cita um post de blog sobre vacinação, sem caso específico, como exemplo do que pode. | Res. 1.649/2025 art. 7º; Código arts. 27 e 28 |
| Número de registro | Obrigatório | Anúncio traz nome, profissão e número de inscrição no CRMV. A publicidade de estabelecimento veterinário traz o nome e o número de inscrição do responsável técnico. | Res. 1.649/2025 art. 4º; Código art. 28 I |

**Na prática, para SEO**

- Página de serviço pode mostrar o valor da consulta ou da vacina, mas não de cirurgia ou procedimento que depende de avaliação, e nunca com desconto.
- O manual pede os dados obrigatórios na página principal de cada perfil e em destaque no site: o responsável técnico com o número do CRMV no rodapé resolve.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-veterinarios/>
<!-- END:council-cfmv -->

### COFFITO

<!-- BEGIN:council-coffito -->
**Normas conferidas**

- [Resolução COFFITO 424/2013 (Código de Ética da Fisioterapia)](https://www.coffito.gov.br/nsite/?p=3187): código de ética da fisioterapia, publicado no DOU em 01/08/2013. A página do COFFITO mostra o texto com as alterações posteriores.
- [Resolução COFFITO 425/2013 (Código de Ética da Terapia Ocupacional)](https://www.coffito.gov.br/nsite/?p=3188): código de ética da terapia ocupacional, com as mesmas regras de publicidade da Res. 424/2013.
- [Resolução COFFITO 532/2021](https://www.coffito.gov.br/nsite/?p=18752): divulgação de imagens, textos e áudios de pacientes, com termo de consentimento prévio, publicada no DOU em 07/07/2021. Alterou os arts. 10, 15, 32, 41 e 46 dos dois códigos.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Divulgar declaração, imagem, áudio ou carta de agradecimento de paciente para autopromoção é vedado, salvo autorização expressa do paciente, com termo de consentimento prévio e conteúdo autêntico. | Res. 424/2013 art. 10 V; Res. 532/2021 arts. 1º a 4º |
| Antes e depois | Com condições | Fotos que comparam o quadro antes e depois do tratamento são permitidas com autorização formal prévia do paciente, sem identificação, com dignidade e imagem autêntica, inclusive para finalidade comercial. | Res. 424/2013 art. 15 V e parágrafo único |
| Preço e promoção | Com condições | Afixar honorário fora do local da assistência, ou divulgá-lo de forma incompatível com a dignidade da profissão ou desleal, é vedado. O código não diz se isso alcança preço em site e redes, e não cita promoção nem gratuidade. | Res. 424/2013 arts. 9º VI e 40 I |
| Promessa de resultado | Vedado | Prometer resultado infalível ou terapia sem eficácia comprovada é vedado, assim como expressões sensacionalistas. | Res. 424/2013 arts. 15 III e 46; Res. 532/2021 art. 3º |
| Anúncio pago e redes | Com condições | Os serviços podem ser divulgados em qualquer meio, internet incluída, com exatidão e dignidade. Anúncio pago e impulsionamento não são citados. | Res. 424/2013 arts. 46 a 48 e 51 |
| Avaliações online | Não tratado | Plataformas de avaliação não são tratadas. Republicar avaliação para autopromoção se aproxima da regra da carta de agradecimento (art. 10 V), na leitura desta lista. | n/a |
| Site e conteúdo | Com condições | Textos, imagens e vídeos com orientação ao paciente seguem o código. O anúncio pode listar especialidades reconhecidas, titulação stricto sensu, contatos, instalações, equipamentos e métodos de tratamento. O profissional responde por impropriedade técnica em artigo e entrevista. | Res. 424/2013 arts. 15 II, 48, 51 e 52 |
| Número de registro | Obrigatório | Anúncio, placa e publicação eletrônica trazem o nome do profissional, a profissão e o número de inscrição no CREFITO. Toda imagem, texto ou áudio publicado traz também a data. | Res. 424/2013 art. 48; Res. 532/2021 art. 4º |

**Na prática, para SEO**

- Página de tratamento com foto de antes e depois precisa do termo de consentimento assinado pelo paciente. O COFFITO publica um modelo de termo na página da Res. 532/2021.
- Os arts. 37 e 39 dos dois códigos foram revogados em cumprimento a uma decisão do CADE, então guias antigos que os citam estão desatualizados.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-fisioterapeutas/>
<!-- END:council-coffito -->

### CONFEA

<!-- BEGIN:council-confea -->
**Normas conferidas**

- [Código de Ética Profissional (Resolução Confea 1.002/2002)](https://normativos.confea.org.br/Ementas/Visualizar?id=542): código de ética em vigor desde 01/08/2003. Cita publicidade só no art. 9º III c.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | O código não trata de depoimentos. | n/a |
| Antes e depois | Não tratado | Não tratado. O código pede o sigilo profissional do interesse do cliente, o que pesa ao mostrar obra de cliente. | Código art. 9º III b |
| Preço e promoção | Não tratado | Divulgar preço não é tratado. O código veda proposta de honorários com valores vis ou extorsivos. | Código art. 10 III b |
| Promessa de resultado | Não tratado | Não há regra sobre promessa de resultado. O código exige informação certa, precisa e objetiva na publicidade e veda artifícios enganosos para conquistar contratos. | Código arts. 9º III c e 10 III c |
| Anúncio pago e redes | Não tratado | Anúncio pago e redes não são tratados. O dever de informação certa na publicidade vale para qualquer meio. | Código art. 9º III c |
| Avaliações online | Não tratado | O código não trata de avaliações online. | n/a |
| Site e conteúdo | Com condições | Divulgar conhecimento científico e tecnológico da profissão é um dever no código, com informação certa e objetiva. | Código art. 9º I d e III c |
| Número de registro | Não tratado | O código não exige o número de registro na publicidade. As exigências de placa de obra vêm da Lei 5.194/1966 e da Res. Confea 407/1996, que esta lista não conferiu. | n/a |

**Na prática, para SEO**

- O código deixa espaço para depoimentos, fotos de projeto e preço, desde que a informação seja correta. Peça autorização ao cliente antes de mostrar o projeto dele.
- Mesmo sem exigência no código, mostrar o nome e o número do CREA no site e nos perfis ajuda buscadores e clientes a confirmar quem é o responsável.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-engenheiros/>
<!-- END:council-confea -->

### CAU/BR

<!-- BEGIN:council-cau -->
**Normas conferidas**

- [Código de Ética e Disciplina (Resolução CAU/BR 52/2013)](https://transparencia.caubr.gov.br/resolucao52/): código de ética de 06/09/2013, sem marca de revogação no portal do CAU/BR.
- [Resolução CAU/BR 198/2020, art. 39](https://transparencia.caubr.gov.br/resolucao198/): fiscalização do exercício profissional e infrações, inclusive em peça publicitária, também on-line.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | O código não trata de depoimentos. | n/a |
| Antes e depois | Não tratado | Não tratado. O que o código exige ao mostrar um projeto é o crédito correto de autoria e coautoria. | Código 3.2.9 e 5.2.12 |
| Preço e promoção | Não tratado | Divulgar preço não é tratado. O código diz que os honorários são estipulados só quando o arquiteto é solicitado a oferecer serviços, e veda incentivo em troca de indicação. Se isso alcança tabela de preço no site não foi confirmado. | Código 5.2.2 e 5.2.3 |
| Promessa de resultado | Não tratado | Não há regra sobre promessa de resultado. O código exige veracidade ao divulgar o trabalho e veda ser representado de modo falso ou enganoso. | Código 3.2.3, 3.2.8 e 3.2.9 |
| Anúncio pago e redes | Não tratado | Anúncio pago e impulsionamento não são tratados. O dever de veracidade vale para qualquer forma de divulgação. | Código 3.2.8 |
| Avaliações online | Não tratado | O código não trata de avaliações online. | n/a |
| Site e conteúdo | Com condições | Promover a arquitetura é um dever no código, com informação verdadeira. Peça publicitária com informação em desacordo com o registro de responsabilidade técnica ou com as atividades registradas é infração. | Código 2.3.5 e 3.2.8; Res. 198/2020 art. 39 XI |
| Número de registro | Obrigatório | Omitir o nome do arquiteto tecnicamente responsável pelo projeto, obra ou serviço divulgado em peça publicitária, inclusive on-line, é infração. O número de registro na publicidade não foi confirmado como exigência. | Res. 198/2020 art. 39 XII |

**Na prática, para SEO**

- Página de portfólio deve nomear o arquiteto responsável e os coautores de cada projeto, o que também dá a buscadores e IAs um autor claro para a obra.
- Os serviços listados no site devem bater com as atividades registradas no CAU.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-arquitetos/>
<!-- END:council-cau -->

## Avaliados e deixados de fora

Conselhos e normas pesquisados que não entraram na lista, ou partes de uma
norma que não puderam ser confirmadas em fonte oficial, com o motivo.

<!-- BEGIN:excluded -->
| Conselho ou norma | Por que ficou de fora |
|---|---|
| OAB, Provimento 236/2026 | Apareceu em resultado de busca, mas a página oficial deu erro na conferência. Não foi possível ver se mexe na publicidade. |
| CFO, Resolução CFO-SEC-286/2026 | Citada em resultado de busca como regra sobre cursos com pacientes. O texto oficial não foi aberto. |
| CFP, Resolução CFP 9/2024 | Norma sobre serviços psicológicos por tecnologias digitais. Não foi confirmado no texto oficial se ela traz regra de publicidade. |
| CFC, Resolução CFC 803/1996 | Antigo código de ética do contador, substituído pela NBC PG 01 em 01/06/2019. Regras ainda citadas em guias, como a vedação de preço aviltado, vinham dela. |
| CFMV, Resolução CFMV 780/2004 | Antiga norma de publicidade da medicina veterinária, revogada pela Res. CFMV 1.675/2025. |
| COFFITO, Resolução COFFITO 391/2011 | Norma sobre propaganda em sites. Não foi confirmado na fonte oficial se segue em vigor. |
| CONFEA, Lei 5.194/1966 e Resolução Confea 407/1996 | Regras de placa de obra e identificação do profissional. Os textos não abriram na conferência. |
| CAU/BR, Lei 12.378/2010 art. 14 | Citada como exigência do nome dos autores em peças publicitárias. O texto não foi aberto em fonte oficial. |
| CFF, COFEN, CFBM e CONFEF | Os conselhos de farmácia, enfermagem, biomedicina e educação física não foram pesquisados nesta versão. |
<!-- END:excluded -->

## Perguntas frequentes

**O profissional pode pedir avaliação no Google aos clientes?**
Nenhuma das normas conferidas proíbe pelo nome. O Google permite pedir a
todos os clientes uma avaliação sincera e proíbe incentivo e pedido só a
clientes satisfeitos. As regras do conselho sobre depoimento,
identificação de paciente e captação continuam valendo para a forma do
pedido e para o que é republicado no site.

**"Não tratado" é o mesmo que permitido?**
Não. Quer dizer que a norma não fala do tema. As regras gerais do
conselho (veracidade, dignidade, sem concorrência desleal), o Código de
Defesa do Consumidor e as políticas da plataforma continuam valendo, e o
conselho regional pode ter leitura própria.

**Essas regras valem para a agência que faz os anúncios?**
As normas obrigam o profissional, que continua responsável pelo que sai
em nome dele, mesmo quando uma agência ou um freelancer produz. Várias
normas dizem isso de forma expressa.

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que cite a fonte (CC BY 4.0).

## Limitações

- Isto não é consultoria jurídica e não substitui a leitura da norma nem
  a consulta ao conselho.
- Cada norma foi lida em fonte oficial (site do conselho ou sistema de
  normas dele) na data da conferência. Normas mudam, e alguns conselhos
  tinham revisão em andamento: a OAB (Provimento 205/2021), o CFO
  (capítulo de publicidade) e o CFN (código novo publicado em 2026).
- Os conselhos regionais (CRM, CRO, CRP e os demais) podem publicar
  regras, pareceres e interpretações próprios, que esta lista não cobre.
- As notas são resumos. O artigo citado em cada linha é a referência.
- Quando a norma é omissa, a lista diz isso. A ligação entre um tema
  omisso e uma regra vizinha vem marcada como leitura desta lista.
- A lista não cobre toda profissão regulamentada. Farmácia (CFF),
  enfermagem (COFEN), biomedicina (CFBM) e educação física (CONFEF), entre
  outras, não estão nesta versão.

## Método

1. A norma em vigor de cada conselho foi procurada e lida em fonte
   oficial: site do conselho, sistema de normas dele ou PDF publicado por
   ele. Blogs e sites de agência serviram só para achar o número da
   norma, nunca como fonte da regra.
2. Em cada tema, o texto da norma foi classificado como permitido, com
   condições, vedado, não tratado ou obrigatório, com o artigo.
3. O que não pôde ser aberto em fonte oficial ficou de fora ou foi
   escrito em linguagem cautelosa, e aparece em
   [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora).
4. As notas práticas de SEO são a leitura do autor sobre a norma aplicada
   a site, anúncio, Perfil da Empresa e conteúdo.

Última conferência: 2026-12-18.

## Formatos dos arquivos

| Arquivo | O que contém |
|---|---|
| [`data/regras.json`](data/regras.json) | Fonte única da lista: temas, conselhos, normas, regras, notas de SEO e o que ficou de fora, em português, inglês e espanhol |
| [`data/regras.csv`](data/regras.csv) | Uma linha por conselho e tema, gerada do JSON, para planilha |
| [`data/normas.csv`](data/normas.csv) | Uma linha por norma, com o link oficial |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera os CSVs e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e
pull request, e falha se os CSVs ou os READMEs estiverem desatualizados.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): a lista irmã para os setores regulados (ANVISA, CONAR, bebidas alcoólicas, tabaco, apostas, CVM, Banco Central, SUSEP e ANS), com os mesmos temas e a mesma tabela.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios brasileiros para SEO local e citações de NAP, com os cadastros oficiais dos conselhos profissionais.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para empresas de serviço brasileiras: clínicas, advocacia, contabilidade, imobiliárias e mais.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorias do Perfil da Empresa no Google em inglês, português e espanhol.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, cada item com fonte primária.

## Como contribuir

Correções, normas novas, mudanças publicadas por um conselho e sugestões
de conselhos para incluir são bem-vindas. Veja
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) para os critérios e o
formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob a licença
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). As normas pertencem aos conselhos que as
publicam.
