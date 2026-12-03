# Simulação de Gerenciamento de Arquivos Abertos e Acesso Concorrente

Programa em C++ desenvolvido para o Trabalho Avaliativo M3 de Sistemas Operacionais.

## Compilar

```bash
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o simulador
```

## Executar

```bash
./simulador
```

O programa solicita no terminal o valor inicial e os incrementos dos processos:

```text
Valor inicial (padrao 100): 100
Incremento do Proc1 (padrao 50): 50
Incremento do Proc2 (padrao 30): 30
```

Também é possível passar os três valores pela entrada padrão:

```bash
printf "100\n50\n30\n" | ./simulador
```

O programa cria ou redefine o arquivo `dados.txt` com o valor informado e demonstra:

- **Situação A:** P1 e P2 iniciam lendo o mesmo valor, produzindo a condição de corrida.
- **Situação B:** P1 obtém o bloqueio e atualiza o arquivo; P2 obtém o bloqueio em seguida e aplica seu incremento ao valor já atualizado.

## Estrutura da implementação

- `Processo` mantém PID, FD, valor local, incremento e etapa atual.
- `abrirArquivo`, `lerValor`, `escreverValor` e `fecharArquivo` representam `open`, `read`, `write` e `close`.
- `executarEtapa` controla individualmente leitura, atualização, escrita e finalização. Essa função é usada nos dois cenários e permite intercalar as operações.

## Relatório

O relatório técnico está disponível em [Relatorio_Tecnico_M3.pdf](Relatorio_Tecnico_M3.pdf).