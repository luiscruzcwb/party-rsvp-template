/**
 * Confirmação de Presença - Festa de [NOME]
 * Google Apps Script - Backend v3
 *
 * Novidades:
 * - Grupo ID por envio (agrupa família/grupo)
 * - Aba "Resumo" com totais automáticos
 *
 * INSTRUÇÕES:
 * 1. Crie uma planilha no Google Sheets
 * 2. Abra Extensions > Apps Script
 * 3. Cole este código no editor
 * 4. Substitua SPREADSHEET_ID pelo ID da sua planilha
 * 5. Faça o deploy como Web App (acesso: Anyone)
 * 6. Copie a URL gerada e cole no arquivo HTML (variável SCRIPT_URL)
 * 7. Execute a função criarAbaResumo() manualmente uma vez (Run > criarAbaResumo)
 */

const SPREADSHEET_ID = 'COLE_O_ID_DA_SUA_PLANILHA_AQUI';
const SHEET_CONFIRMADOS = 'Confirmados';
const SHEET_RECUSAS = 'Recusas';
const SHEET_RESUMO = 'Resumo';

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);
    const ss = SpreadsheetApp.openById(SPREADSHEET_ID);

    const timestamp = Utilities.formatDate(
      new Date(),
      'America/Sao_Paulo',
      'dd/MM/yyyy HH:mm:ss'
    );

    const grupoId = data.grupoId || '';

    if (data.participacao === 'Participarei') {
      let sheet = ss.getSheetByName(SHEET_CONFIRMADOS);

      if (!sheet) {
        sheet = ss.insertSheet(SHEET_CONFIRMADOS);
        sheet.appendRow([
          'Timestamp',
          'Grupo ID',
          'Tipo',
          'Nome',
          'Idade (criança)',
          'Restrição alimentar'
        ]);
        sheet.getRange(1, 1, 1, 6).setFontWeight('bold');
      }

      const restricao = data.restricao || 'Nenhuma';

      if (data.adultos && data.adultos.length > 0) {
        data.adultos.forEach(function(adulto) {
          sheet.appendRow([
            timestamp,
            grupoId,
            'Adulto',
            adulto.nome || '',
            '',
            restricao
          ]);
        });
      }

      if (data.criancas && data.criancas.length > 0) {
        data.criancas.forEach(function(crianca) {
          sheet.appendRow([
            timestamp,
            grupoId,
            'Criança',
            crianca.nome || '',
            crianca.idade !== '' ? crianca.idade + ' ano(s)' : '',
            restricao
          ]);
        });
      }

    } else if (data.participacao === 'Não participarei') {
      let sheet = ss.getSheetByName(SHEET_RECUSAS);

      if (!sheet) {
        sheet = ss.insertSheet(SHEET_RECUSAS);
        sheet.appendRow([
          'Timestamp',
          'Grupo ID',
          'Nome'
        ]);
        sheet.getRange(1, 1, 1, 3).setFontWeight('bold');
      }

      sheet.appendRow([
        timestamp,
        grupoId,
        data.nomeRecusa || ''
      ]);
    }

    return ContentService
      .createTextOutput(JSON.stringify({ status: 'success' }))
      .setMimeType(ContentService.MimeType.JSON);

  } catch (error) {
    return ContentService
      .createTextOutput(JSON.stringify({ status: 'error', message: error.toString() }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function doGet() {
  return ContentService
    .createTextOutput(JSON.stringify({ status: 'ok', message: 'Endpoint ativo.' }))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Cria a aba "Resumo" com fórmulas de totalização automática.
 * Execute esta função MANUALMENTE uma vez após criar a planilha.
 * Menu: Run > criarAbaResumo
 */
function criarAbaResumo() {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);

  // Remove aba existente se houver
  const existing = ss.getSheetByName(SHEET_RESUMO);
  if (existing) ss.deleteSheet(existing);

  const sheet = ss.insertSheet(SHEET_RESUMO);

  // Título
  sheet.getRange('A1').setValue('📊 Resumo - Festa de [NOME]');
  sheet.getRange('A1').setFontSize(14).setFontWeight('bold');

  // Seção: Confirmados
  sheet.getRange('A3').setValue('Confirmados').setFontWeight('bold').setFontSize(11);

  sheet.getRange('A4').setValue('Total de Adultos');
  sheet.getRange('B4').setFormula(
    '=IFERROR(COUNTIF(Confirmados!C:C,"Adulto"),0)'
  );

  sheet.getRange('A5').setValue('Total de Crianças');
  sheet.getRange('B5').setFormula(
    '=IFERROR(COUNTIF(Confirmados!C:C,"Criança"),0)'
  );

  sheet.getRange('A6').setValue('Total Geral de Convidados');
  sheet.getRange('B6').setFormula('=B4+B5');
  sheet.getRange('A6:B6').setFontWeight('bold');

  sheet.getRange('A7').setValue('Total de Grupos/Famílias');
  sheet.getRange('B7').setFormula(
    '=IFERROR(COUNTA(UNIQUE(FILTER(Confirmados!B2:B, Confirmados!B2:B<>""))),0)'
  );

  // Seção: Recusas
  sheet.getRange('A9').setValue('Recusas').setFontWeight('bold').setFontSize(11);

  sheet.getRange('A10').setValue('Total de Recusas');
  sheet.getRange('B10').setFormula(
    '=IFERROR(COUNTA(Recusas!C2:C),0)'
  );

  // Seção: Crianças por faixa etária
  sheet.getRange('A12').setValue('Crianças por Idade').setFontWeight('bold').setFontSize(11);

  sheet.getRange('A13').setValue('Menos de 1 ano');
  sheet.getRange('B13').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"0 ano(s)"),0)'
  );

  sheet.getRange('A14').setValue('1 ano');
  sheet.getRange('B14').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"1 ano(s)"),0)'
  );

  sheet.getRange('A15').setValue('2 anos');
  sheet.getRange('B15').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"2 ano(s)"),0)'
  );

  sheet.getRange('A16').setValue('3 anos');
  sheet.getRange('B16').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"3 ano(s)"),0)'
  );

  sheet.getRange('A17').setValue('4 anos');
  sheet.getRange('B17').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"4 ano(s)"),0)'
  );

  sheet.getRange('A18').setValue('5 a 8 anos');
  sheet.getRange('B18').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"5 ano(s)")+COUNTIF(Confirmados!E:E,"6 ano(s)")+COUNTIF(Confirmados!E:E,"7 ano(s)")+COUNTIF(Confirmados!E:E,"8 ano(s)"),0)'
  );

  sheet.getRange('A19').setValue('9 a 12 anos');
  sheet.getRange('B19').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"9 ano(s)")+COUNTIF(Confirmados!E:E,"10 ano(s)")+COUNTIF(Confirmados!E:E,"11 ano(s)")+COUNTIF(Confirmados!E:E,"12 ano(s)"),0)'
  );

  sheet.getRange('A20').setValue('13 a 17 anos');
  sheet.getRange('B20').setFormula(
    '=IFERROR(COUNTIF(Confirmados!E:E,"13 ano(s)")+COUNTIF(Confirmados!E:E,"14 ano(s)")+COUNTIF(Confirmados!E:E,"15 ano(s)")+COUNTIF(Confirmados!E:E,"16 ano(s)")+COUNTIF(Confirmados!E:E,"17 ano(s)"),0)'
  );

  // Seção: Restrições alimentares
  sheet.getRange('A22').setValue('Restrições Alimentares').setFontWeight('bold').setFontSize(11);

  sheet.getRange('A23').setValue('Convidados com restrição');
  sheet.getRange('B23').setFormula(
    '=IFERROR(COUNTIFS(Confirmados!F:F,"<>Nenhuma",Confirmados!F:F,"<>"),0)'
  );

  // Formatação
  sheet.setColumnWidth(1, 250);
  sheet.setColumnWidth(2, 120);
  sheet.getRange('B4:B23').setHorizontalAlignment('center').setFontSize(12);
  sheet.getRange('B6').setFontSize(14);

  SpreadsheetApp.flush();
}
