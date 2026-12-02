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

O programa cria ou redefine o arquivo `dados.txt` em 100 e demonstra:

- **Situação A:** P1 e P2 iniciam lendo o mesmo valor, produzindo a condição de corrida e finalizando em 130.
- **Situação B:** P1 obtém o bloqueio, lê, atualiza e grava 150; P2 obtém o bloqueio em seguida, lê 150 e grava 180.

## Estrutura da implementação

- `Processo` mantém PID, FD, valor local, incremento e etapa atual.
- `abrirArquivo`, `lerValor`, `escreverValor` e `fecharArquivo` representam `open`, `read`, `write` e `close`.
- `executarEtapa` controla individualmente leitura, atualização, escrita e finalização. Essa função é usada nos dois cenários e permite intercalar as operações.

## Relatório

O relatório técnico está disponível em [Relatorio_Tecnico_M3.pdf](Relatorio_Tecnico_M3.pdf).