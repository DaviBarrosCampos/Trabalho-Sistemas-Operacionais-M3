from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUTPUT = "Relatorio_Tecnico_M3.pdf"
GITHUB = "https://github.com/DaviBarrosCampos/Trabalho-Sistemas-Operacionais-M3"
INTEGRANTES = "Miguel Pezzini Kuhr; Davi Barros"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=2.0 * cm,
    leftMargin=2.0 * cm,
    topMargin=2.0 * cm,
    bottomMargin=2.0 * cm,
    title="Relatório Técnico — Trabalho M3",
)

styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="TitleCenter",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=14,
        leading=18,
        spaceAfter=6,
    )
)
styles.add(
    ParagraphStyle(
        name="SubtitleCenter",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        leading=14,
        spaceAfter=4,
    )
)
styles.add(
    ParagraphStyle(
        name="MetaCenter",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=10,
        leading=13,
        spaceAfter=3,
    )
)
styles.add(
    ParagraphStyle(
        name="Section",
        parent=styles["Heading1"],
        fontSize=12,
        leading=16,
        spaceBefore=14,
        spaceAfter=8,
        fontName="Helvetica-Bold",
    )
)
styles.add(
    ParagraphStyle(
        name="SubSection",
        parent=styles["Heading2"],
        fontSize=11,
        leading=14,
        spaceBefore=10,
        spaceAfter=6,
        fontName="Helvetica-Bold",
    )
)
styles.add(
    ParagraphStyle(
        name="Body",
        parent=styles["BodyText"],
        fontSize=11,
        leading=15,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
)
styles.add(
    ParagraphStyle(
        name="CodeBlock",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=8,
        leading=10,
        leftIndent=6,
        backColor=colors.HexColor("#f5f5f5"),
        borderPadding=6,
    )
)

TABLE_HEADER = TableStyle(
    [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#404040")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]
)


def tabela(dados, larguras):
    t = Table(dados, colWidths=larguras, repeatRows=1)
    t.setStyle(TABLE_HEADER)
    return t


story = []

story.append(Spacer(1, 0.3 * cm))
story.append(
    Paragraph(
        "UNIVERSIDADE DO VALE DO ITAJAÍ — UNIVALI",
        styles["TitleCenter"],
    )
)
story.append(
    Paragraph(
        "Disciplina: Sistemas Operacionais — Ciência da Computação",
        styles["SubtitleCenter"],
    )
)
story.append(Spacer(1, 0.4 * cm))
story.append(
    Paragraph(
        "Trabalho Avaliativo — M3<br/>"
        "Simulação de Gerenciamento de Arquivos Abertos e Acesso Concorrente",
        styles["TitleCenter"],
    )
)
story.append(Spacer(1, 0.5 * cm))
story.append(Paragraph(f"<b>Integrantes:</b> {INTEGRANTES}", styles["MetaCenter"]))
story.append(
    Paragraph("Professor: Michael D. C. Alves", styles["MetaCenter"])
)
story.append(Paragraph("Prazo de entrega: 02/12/2026", styles["MetaCenter"]))
story.append(Spacer(1, 0.6 * cm))

story.append(Paragraph("1. Introdução e objetivos", styles["Section"]))
story.append(
    Paragraph(
        "Este trabalho apresenta uma simulação em C++ do acesso concorrente de dois "
        "processos simulados (Proc1 e Proc2) ao arquivo <i>dados.txt</i>. O arquivo "
        "inicia com o valor inteiro 100. Proc1 adiciona 50 e Proc2 adiciona 30; o "
        "resultado esperado, quando a atualização é feita de forma consistente, é 180. "
        "Foram implementados dois cenários: acesso sem sincronização (Situação A) e "
        "acesso com exclusão mútua simplificada (Situação B), conforme o enunciado da "
        "disciplina.",
        styles["Body"],
    )
)

story.append(Paragraph("2. Fundamentação teórica", styles["Section"]))
story.append(
    Paragraph(
        "<b>Arquivo aberto e descritor de arquivo (FD):</b> cada processo que abre um "
        "arquivo recebe um descritor, usado nas operações de leitura e escrita. Na "
        "simulação, Proc1 utiliza o FD 3 e Proc2 o FD 4, representando de forma "
        "simplificada as chamadas equivalentes a <i>open()</i>, <i>read()</i>, "
        "<i>write()</i> e <i>close()</i>.",
        styles["Body"],
    )
)
story.append(
    Paragraph(
        "<b>Acesso concorrente e condição de corrida:</b> surge quando dois ou mais "
        "processos compartilham o mesmo recurso e o resultado final depende da ordem "
        "das operações. Se ambos leem o valor 100 antes que qualquer escrita seja "
        "concluída, cada um calcula sua atualização a partir da mesma base; a última "
        "escrita pode sobrescrever a anterior sem incorporar o incremento do outro "
        "processo — fenômeno típico de condição de corrida.",
        styles["Body"],
    )
)
story.append(
    Paragraph(
        "<b>Exclusão mútua:</b> mecanismo que garante que apenas um processo, por vez, "
        "execute a sequência completa de leitura, atualização e escrita sobre o "
        "recurso compartilhado, preservando a consistência do valor armazenado.",
        styles["Body"],
    )
)

story.append(Paragraph("3. Implementação", styles["Section"]))
story.append(
    Paragraph(
        "A estrutura <i>Processo</i> armazena o nome, o PID, o FD simulado, o "
        "incremento, o valor local e a etapa atual da execução. As funções "
        "<i>abrirArquivo</i>, <i>lerValor</i>, <i>escreverValor</i> e "
        "<i>fecharArquivo</i> encapsulam as operações de arquivo solicitadas. O "
        "controle obrigatório das etapas está na função <i>executarEtapa</i>, "
        "reproduzida abaixo de forma resumida:",
        styles["Body"],
    )
)

code = """void executarEtapa(Processo& processo, const string& nomeArquivo,
                   bool sincronizado, int& donoBloqueio) {
    switch (processo.etapa) {
        case Etapa::Leitura:
            // obtém bloqueio, se sincronizado; lê o arquivo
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
            // libera bloqueio, se sincronizado
            break;
    }
}"""
story.append(Preformatted(code, styles["CodeBlock"]))
story.append(
    Paragraph(
        "O estado de cada processo é mantido entre chamadas sucessivas. O programa "
        "principal intercala manualmente as chamadas a <i>executarEtapa</i> nos dois "
        "cenários, sem uso de threads reais, conforme permitido no enunciado.",
        styles["Body"],
    )
)

story.append(PageBreak())
story.append(Paragraph("4. Resultados e registros de funcionamento", styles["Section"]))

story.append(Paragraph("4.1 Situação A — acesso sem sincronização", styles["SubSection"]))
story.append(
    tabela(
        [
            ["Etapa", "Processo", "Operação", "Valor"],
            ["1", "P1", "Lê o valor do arquivo", "100"],
            ["2", "P2", "Lê o valor do arquivo", "100"],
            ["3", "P1", "Adiciona 50 e escreve", "150"],
            ["4", "P2", "Adiciona 30 e escreve", "130"],
        ],
        [1.4 * cm, 1.8 * cm, 8.4 * cm, 2.0 * cm],
    )
)
story.append(Spacer(1, 0.3 * cm))
story.append(
    Paragraph(
        "Na execução do simulador, Proc1 leu 100, Proc2 leu 100, Proc1 gravou 150 e "
        "Proc2 gravou 130. O valor final sem sincronização foi <b>130</b>, diferente "
        "do esperado (180), evidenciando a condição de corrida.",
        styles["Body"],
    )
)

story.append(Paragraph("4.2 Situação B — acesso com exclusão mútua", styles["SubSection"]))
story.append(
    tabela(
        [
            ["Etapa", "Processo", "Operação", "Valor"],
            ["1", "P1", "Obtém o bloqueio e lê", "100"],
            ["2", "P1", "Adiciona 50 e escreve", "150"],
            ["3", "P1", "Libera o bloqueio", "150"],
            ["4", "P2", "Obtém o bloqueio e lê", "150"],
            ["5", "P2", "Adiciona 30 e escreve", "180"],
            ["6", "P2", "Libera o bloqueio", "180"],
        ],
        [1.4 * cm, 1.8 * cm, 8.4 * cm, 2.0 * cm],
    )
)
story.append(Spacer(1, 0.3 * cm))
story.append(
    Paragraph(
        "Com exclusão mútua, Proc1 concluiu toda a sequência (leitura, atualização, "
        "escrita e liberação do bloqueio) antes de Proc2 iniciar. Proc2 leu 150, "
        "somou 30 e gravou 180. O valor final foi <b>180</b>, consistente com o "
        "resultado esperado.",
        styles["Body"],
    )
)

story.append(Paragraph("5. Análise comparativa dos cenários", styles["Section"]))
story.append(
    Paragraph(
        "No primeiro cenário, as leituras de P1 e P2 foram intercaladas antes das "
        "escritas. Ambas as atualizações partiram do valor 100. Quando P2 gravou 130, "
        "substituiu o 150 produzido por P1, de modo que o incremento de 50 de P1 foi "
        "perdido. Esse comportamento caracteriza uma condição de corrida e explica o "
        "resultado incorreto.",
        styles["Body"],
    )
)
story.append(
    Paragraph(
        "No segundo cenário, o bloqueio impediu que P2 executasse a sequência de "
        "acesso ao arquivo enquanto P1 não concluísse suas etapas. P2 passou a operar "
        "sobre o valor já atualizado (150), produzindo 180 ao final. A exclusão mútua "
        "serializou o acesso ao recurso compartilhado e preservou a consistência dos "
        "dados.",
        styles["Body"],
    )
)

story.append(Paragraph("6. Compilação, execução e código-fonte", styles["Section"]))
story.append(
    Preformatted(
        "g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o simulador\n./simulador",
        styles["CodeBlock"],
    )
)
story.append(Spacer(1, 0.2 * cm))
story.append(
    Paragraph(
        f'Repositório com o código-fonte: <a href="{GITHUB}" color="blue">'
        f"{GITHUB}</a>",
        styles["Body"],
    )
)

story.append(Paragraph("7. Considerações finais", styles["Section"]))
story.append(
    Paragraph(
        "A atividade demonstrou que, sem mecanismos de sincronização, o acesso "
        "concorrente a um arquivo compartilhado pode comprometer a consistência dos "
        "dados. A implementação representou PIDs, descritores de arquivo e operações "
        "equivalentes a abertura, leitura, escrita e fechamento. A função "
        "<i>executarEtapa</i> centralizou o controle das etapas e foi utilizada nos "
        "dois cenários, permitindo comparar diretamente os efeitos da condição de "
        "corrida e da exclusão mútua.",
        styles["Body"],
    )
)

doc.build(story)
print(f"Gerado: {OUTPUT}")