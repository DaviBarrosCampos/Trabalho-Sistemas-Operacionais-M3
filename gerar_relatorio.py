from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted

OUTPUT = "Relatorio_Tecnico_M3.pdf"
GITHUB = "https://github.com/DaviBarrosCampos/Trabalho-Sistemas-Operacionais-M3"

doc = SimpleDocTemplate(OUTPUT, pagesize=A4,
    rightMargin=1.8 * cm, leftMargin=1.8 * cm,
    topMargin=1.6 * cm, bottomMargin=1.6 * cm,
    title="Relatorio Tecnico - Trabalho M3")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER,
    fontSize=16, leading=20, spaceAfter=12))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading1"], fontSize=12,
    leading=15, spaceBefore=10, spaceAfter=6))
styles.add(ParagraphStyle(name="Body", parent=styles["BodyText"], fontSize=10,
    leading=13))
styles.add(ParagraphStyle(name="CodeBlock", parent=styles["Code"], fontName="Courier",
    fontSize=7, leading=9, leftIndent=8))

story = []
story.append(Paragraph("UNIVERSIDADE DO VALE DO ITAJAI - UNIVALI<br/>Sistemas Operacionais - Ciencia da Computacao", styles["TitleCenter"]))
story.append(Paragraph("TRABALHO AVALIATIVO - M3<br/>Simulacao de Gerenciamento de Arquivos Abertos e Acesso Concorrente", styles["TitleCenter"]))
story.append(Paragraph("Equipe: completar os nomes dos integrantes", styles["Body"]))
story.append(Paragraph("Professor: Michael D. C. Alves", styles["Body"]))
story.append(Paragraph("Prazo: 02/12/2026", styles["Body"]))
story.append(Spacer(1, 0.5 * cm))

story.append(Paragraph("1. Introducao e objetivos", styles["Section"]))
story.append(Paragraph(
    "Este trabalho apresenta uma simulacao em C++ do acesso concorrente de dois "
    "processos ao arquivo dados.txt. O arquivo inicia com o valor inteiro 100. "
    "Proc1 adiciona 50 e Proc2 adiciona 30. O resultado correto e 180. Foram "
    "implementados um cenario sem sincronizacao e outro com exclusao mutua.", styles["Body"]))

story.append(Paragraph("2. Fundamentacao teorica", styles["Section"]))
story.append(Paragraph(
    "<b>Arquivo aberto e descritor de arquivo (FD):</b> um processo identifica um "
    "arquivo aberto por meio de uma referencia chamada descritor de arquivo. Nesta "
    "simulacao, Proc1 usa FD 3 e Proc2 usa FD 4, equivalentes simplificados a open(), "
    "read(), write() e close().<br/><br/>"
    "<b>Acesso concorrente e condicao de corrida:</b> ocorre quando o resultado "
    "depende da ordem dos acessos de processos que compartilham dados. Aqui, ambos "
    "podem ler 100 antes de uma escrita ser concluida. O ultimo resultado pode "
    "sobrescrever o anterior sem incorporar a atualizacao perdida.<br/><br/>"
    "<b>Exclusao mutua:</b> garante que apenas um processo execute a sequencia de "
    "leitura, atualizacao e escrita por vez.", styles["Body"]))

story.append(Paragraph("3. Implementacao", styles["Section"]))
story.append(Paragraph(
    "A estrutura Processo representa PID, FD, incremento, valor local e a etapa atual "
    "da execucao. As funcoes abrirArquivo, lerValor, escreverValor e fecharArquivo "
    "representam as operacoes equivalentes solicitadas.", styles["Body"]))

code = """void executarEtapa(Processo& processo, const string& nomeArquivo,
                   bool sincronizado, int& donoBloqueio) {
    switch (processo.etapa) {
        case Etapa::Leitura:
            if (sincronizado && donoBloqueio == -1)
                donoBloqueio = processo.pid;
            if (processo.fd == -1)
                abrirArquivo(nomeArquivo, processo);
            processo.valorLocal = lerValor(nomeArquivo);
            processo.etapa = Etapa::Atualizacao;
            break;
        case Etapa::Atualizacao:
            processo.valorLocal += processo.incremento;
            processo.etapa = Etapa::Escrita;
            break;
        case Etapa::Escrita:
            escreverValor(nomeArquivo, processo.valorLocal);
            processo.etapa = Etapa::Finalizacao;
            break;
        case Etapa::Finalizacao:
            fecharArquivo(nomeArquivo, processo);
            processo.concluido = true;
            if (sincronizado)
                donoBloqueio = -1;
            break;
    }
}"""
story.append(Preformatted(code, styles["CodeBlock"]))
story.append(Paragraph(
    "A funcao mantem o estado de cada processo no campo etapa e pode ser chamada "
    "uma vez por vez. O programa controla explicitamente a ordem das operacoes nos "
    "dois cenarios. Ela foi utilizada obrigatoriamente em ambos.", styles["Body"]))

story.append(PageBreak())
story.append(Paragraph("4. Resultados e registros", styles["Section"]))
story.append(Paragraph("<b>Situacao A - sem sincronizacao</b>", styles["Body"]))
table_a = [
    ["Etapa", "Processo", "Operacao", "Valor"],
    ["1", "P1", "Le o valor do arquivo", "100"],
    ["2", "P2", "Le o valor do arquivo", "100"],
    ["3", "P1", "Adiciona 50 e escreve", "150"],
    ["4", "P2", "Adiciona 30 e escreve", "130"],
]
t = Table(table_a, colWidths=[1.2 * cm, 2 * cm, 7 * cm, 2 * cm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
]))
story.append(t)
story.append(Paragraph(
    "O registro obtido foi: Proc1 leu 100; Proc2 leu 100; Proc1 escreveu 150; "
    "Proc2 escreveu 130. Logo, o valor final sem sincronizacao foi 130.", styles["Body"]))

story.append(Paragraph("<b>Situacao B - com exclusao mutua</b>", styles["Body"]))
table_b = [
    ["Etapa", "Processo", "Operacao", "Valor"],
    ["1", "P1", "Obtem bloqueio e le", "100"],
    ["2", "P1", "Adiciona 50 e escreve", "150"],
    ["3", "P1", "Libera bloqueio", "150"],
    ["4", "P2", "Obtem bloqueio e le", "150"],
    ["5", "P2", "Adiciona 30 e escreve", "180"],
    ["6", "P2", "Libera bloqueio", "180"],
]
t = Table(table_b, colWidths=[1.2 * cm, 2 * cm, 7 * cm, 2 * cm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
]))
story.append(t)
story.append(Paragraph(
    "O registro obtido foi: Proc1 obteve o bloqueio, leu 100, escreveu 150 e liberou "
    "o bloqueio; Proc2 obteve o bloqueio, leu 150, escreveu 180 e liberou o bloqueio.",
    styles["Body"]))

story.append(Paragraph("5. Analise comparativa", styles["Section"]))
story.append(Paragraph(
    "No primeiro cenario, a leitura de P1 e P2 foi intercalada antes das escritas. "
    "As duas atualizacoes partiram da mesma base, 100. A escrita de P2 substituiu "
    "150 por 130, de modo que o incremento de P1 foi perdido. Isso caracteriza "
    "uma condicao de corrida e explica o resultado incorreto.<br/><br/>"
    "No segundo cenario, o bloqueio impediu P2 de entrar na sequencia antes de P1 "
    "concluir. P2 leu o novo valor 150 e somou 30, produzindo 180. A exclusao mutua "
    "preservou a consistencia ao transformar o acesso concorrente em uma ordem "
    "sequencial segura.", styles["Body"]))

story.append(Paragraph("6. Compilacao e execucao", styles["Section"]))
story.append(Preformatted(
    "g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o simulador\n./simulador",
    styles["CodeBlock"]))
story.append(Paragraph("Codigo-fonte no GitHub: " + GITHUB, styles["Body"]))

story.append(Paragraph("7. Consideracoes finais", styles["Section"]))
story.append(Paragraph(
    "A atividade demonstrou que estruturas de exclusao sao necessarias quando varios "
    "processos atualizam um recurso compartilhado. A implementacao representou PIDs, "
    "FDs, open/close e read/write de forma simplificada. A funcao propria executarEtapa "
    "manteve o estado entre chamadas e foi usada nos dois cenarios.", styles["Body"]))

doc.build(story)
