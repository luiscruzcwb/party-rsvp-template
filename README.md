# 🎉 Party RSVP Template

Formulário de confirmação de presença para festas, com tema personalizável, integração com Google Sheets e hospedagem via GitHub Pages.

Uma alternativa ao Google Forms com visual customizado, animações e funcionalidades extras como proteção contra duplicatas, agrupamento por família e painel de resumo automático.

![Preview](assets/preview.png)

## Funcionalidades

**Formulário:**
- Tema visual personalizável (o exemplo usa tema Frozen com flocos de neve e aurora boreal)
- Lista dinâmica de convidados com botão "+ Adicionar" para adultos e crianças
- Seleção de idade por dropdown (obrigatório para crianças)
- Campo de restrição alimentar
- Fluxo condicional: quem recusa informa apenas o nome
- Validação de campos obrigatórios com feedback visual
- Proteção contra envios duplicados via localStorage
- Bloqueio automático após data limite de confirmação
- Botão de compartilhamento via WhatsApp com mensagem pré-formatada
- Botão de copiar link com feedback visual
- Link direto para Google Maps no endereço do evento
- Overlay de confirmação com lembrete de data e local
- Design responsivo (mobile-first)

**Planilha (Google Sheets):**
- Gravação automática de cada convidado em linha separada
- Identificador de grupo/família por envio
- Aba "Confirmados" com tipo (Adulto/Criança), nome, idade e restrição alimentar
- Aba "Recusas" com nome de quem não poderá ir
- Aba "Resumo" com totais automáticos via fórmulas (adultos, crianças, total geral, grupos, faixas etárias, restrições)

**Imagem de convite:**
- Script Python (Pillow) para gerar imagem 1080x1920 (formato WhatsApp/Stories)
- Flocos de neve geométricos, gradiente e efeitos de aurora
- Informações do evento, local, estacionamento e prazo de confirmação

## Pré-requisitos

- Conta no [Google](https://accounts.google.com) (para Google Sheets + Apps Script)
- Conta no [GitHub](https://github.com) (para hospedagem via GitHub Pages)
- Python 3.8+ com Pillow (apenas para gerar a imagem de convite)

## Início Rápido

O guia completo de configuração está em [`docs/SETUP.md`](docs/SETUP.md). Abaixo, um resumo dos passos:

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/party-rsvp-template.git
cd party-rsvp-template
```

### 2. Personalize o formulário

Edite o arquivo `index.html` e substitua os placeholders marcados com `[PLACEHOLDER]`:

| Placeholder | Descrição | Exemplo |
|---|---|---|
| `[NOME_DA_CRIANCA]` | Nome do aniversariante | Helena |
| `[IDADE]` | Idade que vai fazer | 4 |
| `[DATA_EXTENSO]` | Data por extenso | 26 de março de 2026 |
| `[HORARIO]` | Horário da festa | 19h |
| `[NOME_DO_LOCAL]` | Nome do buffet/espaço | Buffet Arca de Noé |
| `[COMPLEMENTO_LOCAL]` | Complemento (se houver) | Clube Mercês |
| `[ENDERECO]` | Endereço completo | R. Valério Haisi, 262 |
| `[BAIRRO_CIDADE_UF]` | Bairro, Cidade/UF | Santa Felicidade, Curitiba/PR |
| `[DATA_LIMITE]` | Prazo de confirmação | 15/03/2026 |
| `[GOOGLE_MAPS_QUERY]` | Busca para o Google Maps | Buffet+Arca+de+Noé+Curitiba |
| `[URL_DO_FORMULARIO]` | URL final do formulário | https://seusite.com/festa |
| `[SCRIPT_URL]` | URL do Google Apps Script | https://script.google.com/macros/s/.../exec |

### 3. Configure o Google Sheets + Apps Script

Siga as instruções detalhadas em [`docs/SETUP.md`](docs/SETUP.md).

### 4. Publique via GitHub Pages

Faça push do repositório e ative o GitHub Pages nas configurações.

### 5. Gere a imagem de convite (opcional)

```bash
pip install Pillow
python convite-generator.py
```

## Estrutura do Repositório

```
party-rsvp-template/
├── index.html              # Formulário principal (frontend)
├── Code.gs                 # Google Apps Script (backend)
├── convite-generator.py    # Gerador de imagem de convite
├── docs/
│   └── SETUP.md            # Guia completo de configuração
├── assets/
│   └── preview.png         # Preview do formulário
├── LICENSE
└── README.md
```

## Personalização de Tema

O tema visual é controlado por variáveis CSS no `:root` do `index.html`. Para alterar as cores:

```css
:root {
    --ice-deep: #1a3a5c;       /* Cor principal escura */
    --ice-mid: #2d6a9f;        /* Cor principal média */
    --ice-light: #7ec8e3;      /* Cor de destaque clara */
    --crystal-purple: #8b5fbf; /* Cor de acento */
    --warm-gold: #d4a843;      /* Cor de avisos/destaques */
}
```

O gradiente de fundo do `body` e os efeitos de aurora também podem ser ajustados para qualquer tema (Patrulha Canina, Princesas, Super-heróis, etc.).

## Estrutura da Planilha

### Aba "Confirmados"

| Timestamp | Grupo ID | Tipo | Nome | Idade (criança) | Restrição alimentar |
|---|---|---|---|---|---|
| 20/02/2026 19:00:00 | K7NP3X | Adulto | João Silva | | Nenhuma |
| 20/02/2026 19:00:00 | K7NP3X | Criança | Maria | 4 ano(s) | Nenhuma |

### Aba "Recusas"

| Timestamp | Grupo ID | Nome |
|---|---|---|
| 20/02/2026 20:15:00 | M2RT8Y | Carlos Souza |

### Aba "Resumo"

Totais calculados automaticamente por fórmulas:
- Total de adultos, crianças e total geral
- Total de grupos/famílias
- Total de recusas
- Crianças por faixa etária
- Convidados com restrição alimentar

## Tecnologias Utilizadas

- HTML5, CSS3, JavaScript (Vanilla)
- Google Apps Script
- Google Sheets
- GitHub Pages
- Python + Pillow (geração de imagem)

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

Ideias para contribuição:
- Novos temas visuais (adicionar na pasta `themes/`)
- Suporte a múltiplos idiomas
- Integração com outros serviços (Telegram, Email)
- Testes automatizados
