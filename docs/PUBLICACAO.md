# Publicação do Repositório

## Passo 1: Criar o repositório no GitHub

1. Acesse https://github.com/new
2. **Repository name:** `party-rsvp-template`
3. **Description:** `Template de formulário RSVP para festas com tema personalizável, Google Sheets e GitHub Pages`
4. **Visibility:** Public
5. **NÃO** marque "Add a README"
6. Clique em **Create repository**

## Passo 2: Push dos arquivos

```bash
cd party-rsvp-template

git init
git branch -M main
git add .
git commit -m "feat: template inicial do formulário RSVP"
git remote add origin https://github.com/SEU_USUARIO/party-rsvp-template.git
git push -u origin main
```

## Passo 3: Configurar o repositório no GitHub

### Topics

Vá em **Settings > About** (ícone de engrenagem ao lado de "About") e adicione:

- `rsvp`
- `party`
- `google-sheets`
- `google-apps-script`
- `github-pages`
- `template`
- `javascript`
- `frontend`

### Template (opcional)

Em **Settings > General**, marque **Template repository** para que outros possam usar o botão "Use this template" no GitHub.

## Passo 4: Atualizar o post do LinkedIn

Substitua `SEU_USUARIO` pelo seu username do GitHub no texto do post (arquivo `docs/LINKEDIN-POST.md`).
