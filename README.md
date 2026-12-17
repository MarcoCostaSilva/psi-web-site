<h1 align="center">Clínica P Clin: Institutional Website<br>Clínica P Clin: Site Institucional</h1>

<p align="center">
  <img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white">
  <img alt="CSS3" src="https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black">
  <img alt="Schema.org" src="https://img.shields.io/badge/Schema.org-JSON--LD-005A9C?style=flat">
  <img alt="WhatsApp" src="https://img.shields.io/badge/WhatsApp-wa.me-25D366?style=flat&logo=whatsapp&logoColor=white">
  <img alt="axe-core" src="https://img.shields.io/badge/axe--core-4.14-8A2BE2?style=flat">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-2EAD33?style=flat&logo=playwright&logoColor=white">
  <img alt="Status" src="https://img.shields.io/badge/status-demonstra%C3%A7%C3%A3o%20%2F%20demo-f59e0b?style=flat">
  <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white">
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white">
</p>

<p align="center"><a href="#português-pt-br">Português</a> | <a href="#english">English</a></p>

<p align="center">
  <img src="docs/images/desktop_inicio.png" width="95%" alt="Página inicial do site da Clínica P Clin: título Cuidar do corpo e da mente, em um só local, botões de agendamento e logotipo da clínica">
</p>

---

## Português (PT-BR)

Site institucional de uma **clínica multiprofissional de saúde física e mental** (psicologia, nutrição, fisioterapia e musicoterapia), feito em **HTML, CSS e JavaScript puros, em um único arquivo e sem dependências**. É responsivo, tem **agendamento pelo WhatsApp**, dados estruturados para buscadores (Schema.org) e foi pensado para publicação gratuita, como no GitHub Pages.

> **Sobre esta versão.** O site está em **modo demonstração** (`demo: true`). O WhatsApp geral, os horários, o CNPJ e o responsável técnico são **valores ilustrativos** e precisam ser substituídos antes da publicação. Os dados reais da clínica e da equipe só devem ser publicados com autorização da clínica.

### Sumário

- [Visão geral](#visão-geral)
- [Números do projeto](#números-do-projeto)
- [Funcionalidades](#funcionalidades)
- [Capturas de tela](#capturas-de-tela)
- [Como funciona](#como-funciona)
- [Decisões técnicas](#decisões-técnicas)
- [Qualidade e medições](#qualidade-e-medições)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como executar e editar](#como-executar-e-editar)
- [Publicação](#publicação)
- [Limitações e pendências](#limitações-e-pendências)
- [Autor](#autor)
- [Contato](#contato)

### Visão geral

| Item | Descrição |
|---|---|
| Tipo | Site institucional de página única (landing page) |
| Público | Pessoas que procuram atendimento em saúde física e mental |
| Objetivo | Apresentar as especialidades e a equipe e facilitar o primeiro contato pelo WhatsApp |
| Tecnologias | HTML5, CSS3 (Grid, Flexbox, variáveis, `<details>` e `<dialog>`) e JavaScript (ES6+), sem frameworks nem bibliotecas |
| Entrega | Um arquivo, `index.html`, com fontes, logotipo e fotos embutidos |
| Orçamento | Custo zero de hospedagem e de ferramentas |
| Estado | Demonstração para apresentar à clínica, com dados ilustrativos |

### Números do projeto

<p align="center">
  <img src="docs/images/resultados_pt.png" width="95%" alt="Números do projeto: 1 arquivo de 367 KB, 0 requisições externas ao carregar, 0 erros no console, 4 áreas de atendimento, 7 perguntas frequentes e 50 verificações de acessibilidade aprovadas">
</p>

### Funcionalidades

- **Hero** com a proposta da clínica e chamadas para agendar e para ver as especialidades
- **Especialidades** em acordeão (`<details>`), cada uma com descrição, pontos principais e botão que já preenche o formulário
- **Equipe** com foto, função, registro profissional e atalho opcional de WhatsApp individual
- **Como começar** em três passos e **dúvidas frequentes** em acordeão
- **Formulário de agendamento** com nome, especialidade, período, formato (presencial ou online), mensagem opcional e consentimento (LGPD)
- **WhatsApp**: o formulário monta a mensagem e abre o `wa.me`, sem enviar nada a um servidor
- **Mapa sob demanda**: o Google Maps só é carregado se a pessoa clicar em "Mostrar mapa aqui"
- **Política de privacidade** em diálogo nativo e **aviso de crise** (CVV 188 e SAMU 192) no rodapé
- **Dados estruturados** `MedicalClinic` (JSON-LD), gerados a partir dos mesmos dados do site
- **Menu mobile** recolhível, botão flutuante de WhatsApp, link para pular ao conteúdo e respeito a `prefers-reduced-motion`

### Capturas de tela

**Desktop (1440 px)**

<table align="center">
  <tr>
    <td align="center" width="50%"><img src="docs/images/desktop_especialidades.png" alt="Seção de especialidades com a psicologia aberta no acordeão e botão para agendar"></td>
    <td align="center" width="50%"><img src="docs/images/desktop_agendar.png" alt="Formulário de agendamento com nome, especialidade, período, formato, mensagem e consentimento"></td>
  </tr>
  <tr>
    <td align="center"><sub>Especialidades em acordeão</sub></td>
    <td align="center"><sub>Formulário de agendamento (dados fictícios)</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/desktop_como_comecar.png" alt="Seção Como começar, com três passos numerados"></td>
    <td align="center"><img src="docs/images/desktop_duvidas.png" alt="Seção de dúvidas frequentes com a primeira pergunta aberta"></td>
  </tr>
  <tr>
    <td align="center"><sub>Como começar</sub></td>
    <td align="center"><sub>Dúvidas frequentes</sub></td>
  </tr>
</table>

**Mobile (390 px)**

<p align="center">
  <img src="docs/images/mobile_telas.png" width="95%" alt="Quatro telas do site em celular: início, menu aberto, especialidades e formulário de agendamento">
</p>

As capturas não mostram a seção de equipe nem os dados de contato, que contêm dados pessoais dos profissionais.

### Como funciona

<p align="center">
  <img src="docs/images/fluxo_pt.png" width="95%" alt="Fluxo do site: dados em objetos no início do script, renderização em JavaScript, formulário validado e WhatsApp com mensagem pronta">
</p>

Todo o conteúdo editável fica em quatro objetos no início do `<script>`:

| Objeto | O que guarda |
|---|---|
| `CONFIG` | Modo demonstração, WhatsApp, Instagram, endereço, horário de atendimento e texto legal do rodapé |
| `SPECS` | Especialidades: nome, frase curta, texto e lista de pontos |
| `TEAM` | Equipe: nome, função, detalhe, registro profissional, foto e WhatsApp individual (opcional) |
| `FAQ` | Perguntas e respostas |

O JavaScript lê esses objetos e monta as seções, o contato, o rodapé, o mapa e o JSON-LD. Para atualizar o site, basta editar esses dados.

Mensagem que o formulário gera, com dados de exemplo:

```text
Olá! Vim pelo site da Clínica P Clin.
Nome: Maria Exemplo
Interesse: Nutrição
Formato: Online
Melhor período: Manhã
Mensagem: Gostaria de saber sobre horários.
```

### Decisões técnicas

- **Arquivo único e sem dependências.** Nenhuma etapa de build, nenhum `npm`, nenhum CDN. Hospeda-se em qualquer lugar e funciona abrindo o arquivo.
- **Fontes e imagens embutidas.** Cormorant Garamond e Mulish (licença SIL Open Font) em `woff2` codificado em base64, além do logotipo, das fotos e do favicon. Isso elimina chamadas a servidores de fontes e evita o "pisca" de fonte.
- **Privacidade por padrão.** O site não usa cookies, armazenamento local nem rastreadores. O formulário não envia dados a servidor algum: apenas monta o texto e abre o WhatsApp, onde a pessoa decide se envia. O mapa do Google só carrega após o clique, e a página avisa isso.
- **Dados e apresentação separados.** Conteúdo em objetos, HTML gerado por funções, com escape de texto (`esc`) antes de inserir no DOM.
- **Acessibilidade.** Link para pular ao conteúdo, hierarquia de títulos com um único `<h1>`, `aria-label`, `aria-expanded` no menu, anel de foco visível, `role="status"` nas mensagens do formulário e movimento reduzido respeitado.
- **SEO e compartilhamento.** Título e descrição, Open Graph, Twitter Card e dados estruturados `MedicalClinic` com a equipe e o endereço.
- **Design.** Paleta derivada do logotipo da clínica (verde-água e verde-azulado), tipografia serifada nos títulos e responsividade por `clamp()` e pontos de quebra em 860 px e 560 px.

### Qualidade e medições

Medições feitas no `index.html` com Chromium (Playwright) e axe-core 4.14.1, com os acordeões abertos. O script está em [`tools/audit_site.py`](tools/audit_site.py).

| Verificação | Resultado |
|---|---|
| Tamanho do arquivo | 376.204 bytes (367 KB) |
| Requisições externas ao carregar | 0 (desktop e mobile) |
| Erros no console | 0 (desktop e mobile) |
| Estouro horizontal | Nenhum em 1440 px e em 390 px |
| axe-core, regras WCAG 2.0 e 2.1 A e AA e boas práticas | 50 aprovadas e 2 regras com violação, iguais em desktop e mobile |
| Formulário sem WhatsApp configurado | Bloqueia o envio e avisa que o número ainda não foi configurado |
| Formulário sem consentimento | Bloqueia o envio e pede a marcação da caixa |
| Mensagem do WhatsApp | Montada com nome, interesse, formato, período e mensagem |
| Mapa | 0 iframes ao carregar e 1 após o clique |
| Menu mobile e diálogo de privacidade | Abrem corretamente |

**Violações encontradas pelo axe-core (ainda não corrigidas)**

| Regra | Impacto | Onde |
|---|---|---|
| `label-content-name-mismatch` | Sério | Links de WhatsApp individuais da equipe: o `aria-label` não inclui o número que aparece escrito no botão |
| `region` | Moderado | Faixa de demonstração e botão flutuante de WhatsApp, fora de uma região (landmark) |

Para reproduzir:

```bash
pip install -r requirements.txt && playwright install chromium
npm install axe-core --no-save
python tools/audit_site.py
```

### Estrutura do repositório

```text
.
├── index.html            # o site inteiro: HTML, CSS, JavaScript, fontes e imagens
├── tools/
│   └── audit_site.py     # auditoria com Playwright e axe-core
├── docs/images/          # capturas de tela e cards deste README
├── requirements.txt      # playwright (só para a auditoria)
└── README.md
```

### Como executar e editar

1. Clone o repositório e abra o `index.html` no navegador. Não precisa de servidor.
2. Para testar como em produção, sirva a pasta: `python -m http.server 8000` e acesse `http://localhost:8000`.
3. Edite `CONFIG`, `SPECS`, `TEAM` e `FAQ` no início do `<script>`.
4. Ao publicar, mude `demo: true` para `demo: false`. A faixa de demonstração some e o telefone entra nos dados estruturados.

```bash
git clone <URL-deste-repositorio>
cd <pasta-do-repositorio>
python -m http.server 8000
```

### Publicação

Como é um arquivo estático, o site pode ser publicado sem custo no **GitHub Pages** (Settings, Pages, branch `main` e pasta raiz). Ao publicar com o endereço definitivo, troque `og-image.jpg` pelo endereço completo da imagem (por exemplo, `https://seudominio.com.br/og-image.jpg`), porque o WhatsApp só mostra a prévia com endereço completo.

### Limitações e pendências

- **Modo demonstração.** `CONFIG.whatsapp`, horário, CNPJ e responsável técnico são ilustrativos. Enquanto o número não for configurado, o formulário não envia.
- **Dados pessoais no código.** O `index.html` traz nomes, registros profissionais, fotos e telefones da equipe. Publique este repositório só com autorização da clínica e dos profissionais, ou use uma versão com dados fictícios.
- **Acessibilidade.** As duas violações do axe-core acima precisam ser corrigidas. A auditoria automática não substitui testes com leitores de tela e com pessoas usuárias.
- **Imagem de compartilhamento.** O `og-image.jpg` referenciado não faz parte do repositório e precisa de endereço completo.
- **SEO básico.** Não há `robots.txt`, `sitemap.xml` nem `<link rel="canonical">`.
- **Conteúdo.** Textos de FAQ e das especialidades devem ser revisados com a clínica (valores, convênios e formas de atendimento). Confira também se todos os números de `TEAM` são de WhatsApp.
- **Escopo.** O formulário apenas monta uma mensagem. Não há agenda, prontuário nem painel administrativo, e o conteúdo muda editando o código.
- **Navegadores.** Testado no Chromium. O destaque da opção de formato escolhida usa `:has()`, disponível em navegadores atuais.

### Autor

Marco Aurélio Costa da Silva, concepção e desenvolvimento do site.

### Contato

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/marco-costadasilva)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail&logoColor=white)](mailto:marco.dev.data@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/MarcoCostaSilva)
[![Lattes](https://img.shields.io/badge/Lattes-CNPq-blue?style=flat)](https://lattes.cnpq.br/8887305754672433)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-050D1A?style=flat&logo=githubpages&logoColor=00C8FF)](https://marcocostasilva.github.io)

<p align="right"><a href="#português-pt-br">↑ Voltar ao topo</a></p>

---

## English

Institutional website for a **multidisciplinary physical and mental health clinic** (psychology, nutrition, physiotherapy and music therapy), built with **plain HTML, CSS and JavaScript, in a single file with no dependencies**. It is responsive, has **WhatsApp booking** and structured data for search engines (Schema.org), and was designed for free hosting, such as GitHub Pages.

> **About this version.** The site is in **demo mode** (`demo: true`). The general WhatsApp number, opening hours, company tax ID and technical manager are **illustrative values** and must be replaced before publishing. The clinic's and the team's real data should only be published with the clinic's permission.

### Table of contents

- [Overview](#overview)
- [Project numbers](#project-numbers)
- [Features](#features)
- [Screenshots](#screenshots)
- [How it works](#how-it-works)
- [Technical decisions](#technical-decisions)
- [Quality and measurements](#quality-and-measurements)
- [Repository structure](#repository-structure)
- [Running and editing](#running-and-editing)
- [Publishing](#publishing)
- [Limitations and open items](#limitations-and-open-items)
- [Author](#author)
- [Contact](#contact)

### Overview

| Item | Description |
|---|---|
| Type | Single-page institutional website (landing page) |
| Audience | People looking for physical and mental health care |
| Goal | Present the specialties and the team and make the first contact easy through WhatsApp |
| Technologies | HTML5, CSS3 (Grid, Flexbox, variables, `<details>` and `<dialog>`) and JavaScript (ES6+), with no frameworks or libraries |
| Deliverable | One file, `index.html`, with fonts, logo and photos embedded |
| Budget | Zero hosting and tooling cost |
| Status | Demo to present to the clinic, with illustrative data |

### Project numbers

<p align="center">
  <img src="docs/images/resultados_en.png" width="95%" alt="Project numbers: 1 file of 367 KB, 0 external requests on load, 0 console errors, 4 care areas, 7 FAQ items and 50 accessibility checks passed">
</p>

### Features

- **Hero** with the clinic's proposition and calls to book and to see the specialties
- **Specialties** in an accordion (`<details>`), each with a description, key points and a button that pre-fills the form
- **Team** with photo, role, professional registration and an optional individual WhatsApp shortcut
- **How to start** in three steps and **frequently asked questions** in an accordion
- **Booking form** with name, specialty, period, format (in person or online), optional message and consent (LGPD)
- **WhatsApp**: the form composes the message and opens `wa.me`, sending nothing to a server
- **On-demand map**: Google Maps is loaded only if the visitor clicks "Mostrar mapa aqui"
- **Privacy policy** in a native dialog and a **crisis notice** (CVV 188 and SAMU 192) in the footer
- **Structured data** `MedicalClinic` (JSON-LD), generated from the same data as the site
- Collapsible **mobile menu**, floating WhatsApp button, skip-to-content link and `prefers-reduced-motion` support

### Screenshots

**Desktop (1440 px)**

<table align="center">
  <tr>
    <td align="center" width="50%"><img src="docs/images/desktop_especialidades.png" alt="Specialties section with psychology open in the accordion and a booking button"></td>
    <td align="center" width="50%"><img src="docs/images/desktop_agendar.png" alt="Booking form with name, specialty, period, format, message and consent"></td>
  </tr>
  <tr>
    <td align="center"><sub>Specialties accordion</sub></td>
    <td align="center"><sub>Booking form (fictitious data)</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/desktop_como_comecar.png" alt="How to start section with three numbered steps"></td>
    <td align="center"><img src="docs/images/desktop_duvidas.png" alt="FAQ section with the first question open"></td>
  </tr>
  <tr>
    <td align="center"><sub>How to start</sub></td>
    <td align="center"><sub>FAQ</sub></td>
  </tr>
</table>

**Mobile (390 px)**

<p align="center">
  <img src="docs/images/mobile_telas.png" width="95%" alt="Four phone screens of the site: home, open menu, specialties and booking form">
</p>

The screenshots leave out the team section and the contact details, which contain the professionals' personal data. The images are captioned in Portuguese because the site itself is in Portuguese.

### How it works

<p align="center">
  <img src="docs/images/fluxo_en.png" width="95%" alt="Site flow: data in objects at the top of the script, JavaScript rendering, validated form and WhatsApp with a ready message">
</p>

All editable content lives in four objects at the top of the `<script>`:

| Object | What it holds |
|---|---|
| `CONFIG` | Demo mode, WhatsApp, Instagram, address, opening hours and the footer legal text |
| `SPECS` | Specialties: name, short line, text and list of key points |
| `TEAM` | Team: name, role, detail, professional registration, photo and optional individual WhatsApp |
| `FAQ` | Questions and answers |

The JavaScript reads these objects and builds the sections, contact block, footer, map and JSON-LD. To update the site, just edit this data.

Message generated by the form, with sample data (in Portuguese, as the site is):

```text
Olá! Vim pelo site da Clínica P Clin.
Nome: Maria Exemplo
Interesse: Nutrição
Formato: Online
Melhor período: Manhã
Mensagem: Gostaria de saber sobre horários.
```

### Technical decisions

- **Single file, no dependencies.** No build step, no `npm`, no CDN. It can be hosted anywhere and works by opening the file.
- **Embedded fonts and images.** Cormorant Garamond and Mulish (SIL Open Font License) as base64-encoded `woff2`, plus the logo, photos and favicon. This removes calls to font servers and avoids font flashing.
- **Privacy by default.** The site uses no cookies, local storage or trackers. The form sends no data to any server: it only composes the text and opens WhatsApp, where the person decides whether to send it. The Google map loads only after a click, and the page says so.
- **Data and presentation separated.** Content in objects, HTML generated by functions, with text escaping (`esc`) before inserting into the DOM.
- **Accessibility.** Skip link, heading hierarchy with a single `<h1>`, `aria-label`, `aria-expanded` on the menu, visible focus ring, `role="status"` on form messages and reduced motion respected.
- **SEO and sharing.** Title and description, Open Graph, Twitter Card and `MedicalClinic` structured data with the team and address.
- **Design.** Palette derived from the clinic's logo (aqua and teal), serif headings and responsiveness through `clamp()` and breakpoints at 860 px and 560 px.

### Quality and measurements

Measurements taken on `index.html` with Chromium (Playwright) and axe-core 4.14.1, with the accordions open. The script is at [`tools/audit_site.py`](tools/audit_site.py).

| Check | Result |
|---|---|
| File size | 376,204 bytes (367 KB) |
| External requests on load | 0 (desktop and mobile) |
| Console errors | 0 (desktop and mobile) |
| Horizontal overflow | None at 1440 px and 390 px |
| axe-core, WCAG 2.0 and 2.1 A and AA rules plus best practices | 50 passed and 2 rules with violations, the same on desktop and mobile |
| Form without WhatsApp configured | Blocks submission and says the number is not configured yet |
| Form without consent | Blocks submission and asks for the checkbox |
| WhatsApp message | Composed with name, interest, format, period and message |
| Map | 0 iframes on load and 1 after the click |
| Mobile menu and privacy dialog | Open correctly |

**Violations found by axe-core (not fixed yet)**

| Rule | Impact | Where |
|---|---|---|
| `label-content-name-mismatch` | Serious | Individual team WhatsApp links: the `aria-label` does not include the number shown on the button |
| `region` | Moderate | Demo banner and floating WhatsApp button, outside a landmark region |

To reproduce:

```bash
pip install -r requirements.txt && playwright install chromium
npm install axe-core --no-save
python tools/audit_site.py
```

### Repository structure

```text
.
├── index.html            # the whole site: HTML, CSS, JavaScript, fonts and images
├── tools/
│   └── audit_site.py     # audit with Playwright and axe-core
├── docs/images/          # screenshots and cards for this README
├── requirements.txt      # playwright (audit only)
└── README.md
```

### Running and editing

1. Clone the repository and open `index.html` in a browser. No server needed.
2. To test as in production, serve the folder: `python -m http.server 8000` and visit `http://localhost:8000`.
3. Edit `CONFIG`, `SPECS`, `TEAM` and `FAQ` at the top of the `<script>`.
4. When publishing, change `demo: true` to `demo: false`. The demo banner disappears and the phone number enters the structured data.

```bash
git clone <URL-of-this-repository>
cd <repository-folder>
python -m http.server 8000
```

### Publishing

Since it is a static file, the site can be published for free on **GitHub Pages** (Settings, Pages, `main` branch and root folder). When publishing with the final address, replace `og-image.jpg` with the image's full URL (for example, `https://yourdomain.com/og-image.jpg`), because WhatsApp only shows the preview with a full URL.

### Limitations and open items

- **Demo mode.** `CONFIG.whatsapp`, opening hours, company tax ID and technical manager are illustrative. Until the number is configured, the form does not submit.
- **Personal data in the code.** `index.html` contains the team's names, professional registrations, photos and phone numbers. Publish this repository only with the clinic's and the professionals' permission, or use a version with fictitious data.
- **Accessibility.** The two axe-core violations above need fixing. Automated auditing does not replace testing with screen readers and real users.
- **Sharing image.** The referenced `og-image.jpg` is not part of the repository and needs a full URL.
- **Basic SEO.** There is no `robots.txt`, `sitemap.xml` or `<link rel="canonical">`.
- **Content.** FAQ and specialty texts should be reviewed with the clinic (prices, health plans and care formats). Also check that every number in `TEAM` is a WhatsApp number.
- **Scope.** The form only composes a message. There is no scheduling system, medical record or admin panel, and content changes by editing the code.
- **Browsers.** Tested on Chromium. The highlight of the selected format option uses `:has()`, available in current browsers.

### Author

Marco Aurélio Costa da Silva, concept and development of the site.

### Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/marco-costadasilva)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail&logoColor=white)](mailto:marco.dev.data@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/MarcoCostaSilva)
[![Lattes](https://img.shields.io/badge/Lattes-CNPq-blue?style=flat)](https://lattes.cnpq.br/8887305754672433)
[![Portfolio](https://img.shields.io/badge/Portfolio-050D1A?style=flat&logo=githubpages&logoColor=00C8FF)](https://marcocostasilva.github.io)

<p align="right"><a href="#english">↑ Back to top</a></p>
