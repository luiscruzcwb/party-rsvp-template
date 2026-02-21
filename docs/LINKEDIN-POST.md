# Post LinkedIn - Party RSVP Template

Abaixo estão duas versões do post. Escolha a que preferir ou combine elementos de ambas.

---

## Versão 1: Storytelling (foco na jornada pessoal)

```
Minha filha vai fazer 4 anos e o tema da festa é Frozen. Ao invés de usar um Google Forms genérico para o RSVP, resolvi construir algo do zero.

O resultado: um formulário de confirmação de presença com tema customizado, flocos de neve animados, integração direta com Google Sheets e hospedagem grátis no GitHub Pages.

O que o projeto entrega:

- Formulário responsivo com tema visual personalizável (animações CSS, aurora boreal, flocos de neve)
- Lista dinâmica de convidados (adultos e crianças separados, com idade obrigatória)
- Backend em Google Apps Script gravando direto no Google Sheets
- Agrupamento por família/grupo com ID único por envio
- Aba "Resumo" com fórmulas automáticas: total de adultos, crianças, faixas etárias, restrições alimentares
- Proteção contra envio duplicado via localStorage
- Bloqueio automático após a data limite de confirmação
- Botão de compartilhamento via WhatsApp com mensagem pré-formatada
- Link do Google Maps integrado para navegação direta
- Gerador de imagem de convite em Python (Pillow) no formato 1080x1920

Stack: HTML/CSS/JS (vanilla), Google Apps Script, Google Sheets, GitHub Pages, Python + Pillow.

Custo de infraestrutura: R$ 0,00.

Publiquei como template open source para qualquer pessoa reutilizar. Basta clonar, trocar os placeholders pelos dados da sua festa e fazer deploy:
https://github.com/SEU_USUARIO/party-rsvp-template

#OpenSource #WebDevelopment #GoogleSheets #GitHubPages #Frontend #JavaScript #Python #DevLife
```

---

## Versão 2: Técnica (foco na arquitetura e decisões)

```
Criei um template open source de formulário RSVP para festas que substitui o Google Forms por uma solução customizada com zero custo de infraestrutura.

A motivação veio de uma necessidade real: precisava de um convite digital para uma festa infantil, mas queria controle total sobre o visual, os dados e a experiência do usuário.

Arquitetura:

Frontend: HTML/CSS/JS estático hospedado no GitHub Pages, com tema visual parametrizado por variáveis CSS. Animações em CSS puro (flocos de neve, aurora boreal). Zero frameworks, zero build step.

Backend: Google Apps Script recebendo POST via fetch (mode: no-cors). Grava cada convidado como linha individual no Google Sheets, com ID de grupo para agrupar envios de uma mesma família.

Dados: Google Sheets com 3 abas automáticas. "Confirmados" (tipo, nome, idade, restrição), "Recusas" (nome) e "Resumo" (fórmulas COUNTIF/COUNTA/UNIQUE para totais em tempo real).

Funcionalidades que um Google Forms não oferece:

- Lista dinâmica de convidados com campos condicionais (criança exige idade)
- Agrupamento por família/envio
- Proteção contra duplicatas (localStorage)
- Bloqueio automático por data limite
- Compartilhamento nativo via WhatsApp
- Link de navegação integrado (Google Maps)
- Visual totalmente customizado com animações

Inclui também um gerador de imagem de convite em Python (Pillow), formato 1080x1920 para WhatsApp e Stories.

O repositório está público como template reutilizável, com documentação completa em português e placeholders marcados para personalização:
https://github.com/SEU_USUARIO/party-rsvp-template

#OpenSource #WebDevelopment #GoogleAppsScript #GoogleSheets #GitHubPages #Frontend #JavaScript #Python
```

---

## Notas para publicação

**Antes de postar:**
- Substitua `SEU_USUARIO` pelo seu username do GitHub
- Considere adicionar a imagem de preview (`assets/preview.png`) ou a imagem de convite como mídia do post

**Timing recomendado:**
- Terça, Quarta ou Quinta-feira
- Entre 8h-10h ou 17h-19h (horário de Brasília)

**Engajamento:**
- Responda comentários nas primeiras 2 horas
- Compartilhe em grupos relevantes de desenvolvimento
