# Guia Completo de Configuração

Este guia detalha todos os passos para configurar o formulário de RSVP do zero.

## Passo 1: Criar a Planilha no Google Sheets

1. Acesse [Google Sheets](https://sheets.google.com) e crie uma nova planilha em branco
2. Dê um nome descritivo, por exemplo: `RSVP - Festa [Nome]`
3. Copie o **ID da planilha** da URL do navegador:
   ```
   https://docs.google.com/spreadsheets/d/ESTE_E_O_ID_DA_PLANILHA/edit
   ```
4. Guarde esse ID, pois será usado no próximo passo

**Nota:** Não é necessário criar abas manualmente. O script cria automaticamente as abas "Confirmados" e "Recusas" no primeiro envio.

## Passo 2: Configurar o Google Apps Script

1. Na planilha, acesse **Extensões > Apps Script**
2. Apague o conteúdo padrão do editor
3. Copie e cole todo o conteúdo do arquivo `Code.gs`
4. Localize a linha:
   ```javascript
   const SPREADSHEET_ID = 'COLE_O_ID_DA_SUA_PLANILHA_AQUI';
   ```
5. Substitua `COLE_O_ID_DA_SUA_PLANILHA_AQUI` pelo ID copiado no Passo 1
6. Clique em **Salvar** (Ctrl+S)

## Passo 3: Criar a Aba "Resumo"

1. No editor do Apps Script, selecione a função `criarAbaResumo` no dropdown de funções (ao lado do botão "Executar")
2. Clique em **Executar**
3. Na primeira execução, será solicitada autorização:
   - Clique em "Revisar permissões"
   - Selecione sua conta Google
   - Clique em "Avançado" > "Ir para [nome do projeto]"
   - Clique em "Permitir"
4. Após a execução, volte à planilha e verifique se a aba "Resumo" foi criada com as fórmulas

## Passo 4: Fazer o Deploy do Apps Script

1. No editor do Apps Script, clique em **Implantar > Nova implantação**
2. Clique no ícone de engrenagem ao lado de "Selecionar tipo" e escolha **App da Web**
3. Configure:
   - **Descrição:** `RSVP v1` (ou qualquer descrição)
   - **Executar como:** Eu (seu email)
   - **Quem pode acessar:** Qualquer pessoa
4. Clique em **Implantar**
5. Copie a **URL** gerada (será algo como `https://script.google.com/macros/s/.../exec`)
6. Guarde essa URL para o próximo passo

**Importante:** Sempre que modificar o `Code.gs`, será necessário criar uma **nova implantação** (não basta salvar). Vá em Implantar > Gerenciar implantações > Editar > Nova versão > Implantar.

## Passo 5: Personalizar o Formulário

Abra o arquivo `index.html` e faça as seguintes substituições:

### 5.1 URL do Apps Script

Localize a linha:
```javascript
const SCRIPT_URL = 'COLE_A_URL_DO_SEU_GOOGLE_APPS_SCRIPT_AQUI';
```
Substitua pelo URL copiado no Passo 4.

### 5.2 Data Limite

Localize a linha:
```javascript
const DEADLINE = new Date('2026-03-16T00:00:00-03:00');
```
Altere para a data limite desejada. O formato é `AAAA-MM-DDT00:00:00-03:00` (fuso horário de Brasília). A data informada deve ser o dia **seguinte** ao prazo final, pois o bloqueio ocorre à meia-noite.

Exemplo: se o prazo é 15/03/2026, use `2026-03-16T00:00:00-03:00`.

### 5.3 Informações do Evento

Substitua todos os textos do evento no HTML:
- Nome do aniversariante
- Idade
- Data, horário
- Nome e endereço do local
- Informação sobre estacionamento
- Data limite de confirmação

### 5.4 Link do Google Maps

Localize o link do Google Maps e substitua a query de busca:
```html
href="https://www.google.com/maps/search/?api=1&query=NOME+DO+LOCAL+ENDERECO+CIDADE"
```

### 5.5 Mensagem do WhatsApp

A mensagem é montada automaticamente no JavaScript. Localize a função `setupWhatsAppLink()` e ajuste o texto conforme necessário.

## Passo 6: Testar Localmente

1. Abra o arquivo `index.html` diretamente no navegador
2. Preencha o formulário e envie
3. Verifique na planilha se os dados foram gravados corretamente
4. Teste os cenários:
   - Confirmação com adultos e crianças
   - Recusa (apenas nome)
   - Validação de campos obrigatórios
   - Proteção contra duplicata (tente enviar novamente)
   - Botão "Enviar outra resposta"

## Passo 7: Publicar via GitHub Pages

### Opção A: Domínio próprio (exemplo: seusite.com/festa)

1. Crie um repositório no GitHub (pode ser privado)
2. Crie uma pasta com o nome desejado para a URL (exemplo: `festa/`)
3. Coloque o `index.html` dentro dessa pasta
4. Faça push para o repositório
5. Vá em **Settings > Pages**:
   - Source: Deploy from a branch
   - Branch: `main` / `/ (root)`
6. Configure o domínio customizado se necessário

### Opção B: Usando URL do GitHub Pages

1. Crie um repositório público chamado `festa-rsvp` (ou qualquer nome)
2. Coloque o `index.html` na raiz
3. Ative GitHub Pages em Settings > Pages
4. A URL será: `https://SEU_USUARIO.github.io/festa-rsvp/`

Após publicar, atualize a variável `FORM_URL` no `index.html` se necessário (o padrão usa `window.location.href`).

## Passo 8: Gerar Imagem de Convite (Opcional)

1. Instale a dependência:
   ```bash
   pip install Pillow
   ```
2. Edite o arquivo `convite-generator.py` e substitua os textos do evento
3. Execute:
   ```bash
   python convite-generator.py
   ```
4. A imagem será gerada como `convite.png` na mesma pasta

## Solução de Problemas

### O formulário envia mas a planilha não recebe dados

- Verifique se o ID da planilha no `Code.gs` está correto
- Verifique se o deploy do Apps Script foi feito como "Qualquer pessoa"
- Crie uma **nova implantação** após qualquer alteração no `Code.gs`

### Erro de CORS ao enviar

- O formulário usa `mode: 'no-cors'` no fetch, então a resposta não é legível pelo JavaScript, mas o envio funciona. Verifique a planilha diretamente.

### A aba "Resumo" mostra zeros

- As fórmulas dependem das abas "Confirmados" e "Recusas" existirem. Faça ao menos um envio de teste para que as abas sejam criadas.

### O bloqueio por data não está funcionando

- Verifique o fuso horário na variável `DEADLINE`. O formato deve incluir o offset (exemplo: `-03:00` para Brasília).

### O localStorage não impede duplicatas em outro dispositivo

- A proteção por localStorage funciona apenas no mesmo navegador/dispositivo. Para proteção no servidor, seria necessário implementar verificação por IP ou cookie no Apps Script.
