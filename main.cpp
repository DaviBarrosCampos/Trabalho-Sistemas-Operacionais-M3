#include <fstream>
#include <iostream>
#include <string>
#include <vector>

enum class Etapa {
    Leitura,
    Atualizacao,
    Escrita,
    Finalizacao,
};

struct Processo {
    std::string nome;
    int pid;
    int fd = -1;
    int incremento;
    int valorLocal = 0;
    Etapa etapa = Etapa::Leitura;
    bool concluido = false;
};

struct ResultadoExecucao {
    Processo* processo;
};

int abrirArquivo(const std::string& nome, Processo& processo) {
    std::ifstream teste(nome);
    if (!teste.good()) {
        std::ofstream criar(nome);
        criar << "100";
    }

    processo.fd = processo.pid == 1001 ? 3 : 4;
    std::cout << processo.nome << " (PID " << processo.pid
              << "): open(\"" << nome << "\") -> FD " << processo.fd << '\n';
    return processo.fd;
}

int lerValor(const std::string& nome) {
    std::ifstream arquivo(nome);
    int valor = 0;
    arquivo >> valor;
    return valor;
}

void escreverValor(const std::string& nome, int valor) {
    std::ofstream arquivo(nome, std::ios::trunc);
    arquivo << valor;
}

void fecharArquivo(const std::string& nome, Processo& processo) {
    std::cout << processo.nome << " (PID " << processo.pid
              << "): close(FD " << processo.fd << ") \"" << nome << "\"\n";
    processo.fd = -1;
}

/*
 * Funcao propria de controle das etapas.
 * Mantem a etapa atual no struct Processo. O chamador pode executar um passo
 * por vez e intercalar P1 e P2.
 */
void executarEtapa(Processo& processo, const std::string& nomeArquivo,
                   bool sincronizado, int& donoBloqueio) {
    if (processo.concluido) {
        return;
    }

    switch (processo.etapa) {
        case Etapa::Leitura:
            if (sincronizado) {
                if (donoBloqueio != -1 && donoBloqueio != processo.pid) {
                    std::cout << processo.nome << " aguarda o bloqueio (etapa: leitura)\n";
                    return;
                }
                if (donoBloqueio == -1) {
                    donoBloqueio = processo.pid;
                    std::cout << processo.nome << " (PID " << processo.pid
                              << "): obtem o bloqueio mutuo\n";
                }
            }

            if (processo.fd == -1) {
                abrirArquivo(nomeArquivo, processo);
            }
            processo.valorLocal = lerValor(nomeArquivo);
            std::cout << processo.nome << " (PID " << processo.pid
                      << ", FD " << processo.fd << "): read() -> "
                      << processo.valorLocal << "\n";
            processo.etapa = Etapa::Atualizacao;
            break;

        case Etapa::Atualizacao:
            processo.valorLocal += processo.incremento;
            std::cout << processo.nome << " (PID " << processo.pid
                      << "): atualiza para " << processo.valorLocal << "\n";
            processo.etapa = Etapa::Escrita;
            break;

        case Etapa::Escrita:
            escreverValor(nomeArquivo, processo.valorLocal);
            std::cout << processo.nome << " (PID " << processo.pid
                      << ", FD " << processo.fd << "): write() <- "
                      << processo.valorLocal << "; arquivo agora tem "
                      << lerValor(nomeArquivo) << "\n";
            processo.etapa = Etapa::Finalizacao;
            break;

        case Etapa::Finalizacao:
            fecharArquivo(nomeArquivo, processo);
            processo.concluido = true;
            std::cout << processo.nome << " (PID " << processo.pid
                      << "): finalizou sua operacao\n";
            if (sincronizado && donoBloqueio == processo.pid) {
                donoBloqueio = -1;
                std::cout << processo.nome << " (PID " << processo.pid
                          << "): libera o bloqueio mutuo\n";
            }
            break;
    }
}

void inicializarArquivo(const std::string& nomeArquivo, int valorInicial) {
    std::ofstream arquivo(nomeArquivo, std::ios::trunc);
    arquivo << valorInicial;
}

void executarSemSincronizacao(const std::string& nomeArquivo,
                              int valorInicial, int incrementoP1,
                              int incrementoP2) {
    std::cout << "\n=== Situacao A: acesso sem sincronizacao ===\n";
    inicializarArquivo(nomeArquivo, valorInicial);

    Processo p1{"Proc1", 1001, -1, incrementoP1};
    Processo p2{"Proc2", 1002, -1, incrementoP2};
    int donoBloqueio = -1;

    // Intercalacao controlada que produz a condicao de corrida:
    // P1 e P2 leem 100 antes que P1 grave 150.
    executarEtapa(p1, nomeArquivo, false, donoBloqueio);
    executarEtapa(p2, nomeArquivo, false, donoBloqueio);
    executarEtapa(p1, nomeArquivo, false, donoBloqueio);
    executarEtapa(p1, nomeArquivo, false, donoBloqueio);
    executarEtapa(p1, nomeArquivo, false, donoBloqueio);
    executarEtapa(p2, nomeArquivo, false, donoBloqueio);
    executarEtapa(p2, nomeArquivo, false, donoBloqueio);
    executarEtapa(p2, nomeArquivo, false, donoBloqueio);

    std::cout << "Valor final sem sincronizacao: " << lerValor(nomeArquivo)
              << " (esperado com sincronizacao: "
              << valorInicial + incrementoP1 + incrementoP2 << ")\n";
}

void executarComSincronizacao(const std::string& nomeArquivo,
                              int valorInicial, int incrementoP1,
                              int incrementoP2) {
    std::cout << "\n=== Situacao B: acesso com exclusao mutua ===\n";
    inicializarArquivo(nomeArquivo, valorInicial);

    Processo p1{"Proc1", 1001, -1, incrementoP1};
    Processo p2{"Proc2", 1002, -1, incrementoP2};
    int donoBloqueio = -1;

    // P1 executa a sequencia completa antes de P2 obter o bloqueio.
    while (!p1.concluido) {
        executarEtapa(p1, nomeArquivo, true, donoBloqueio);
    }
    while (!p2.concluido) {
        executarEtapa(p2, nomeArquivo, true, donoBloqueio);
    }

    std::cout << "Valor final com sincronizacao: " << lerValor(nomeArquivo)
              << " (esperado: "
              << valorInicial + incrementoP1 + incrementoP2 << ")\n";
}

int lerInteiro(const std::string& descricao, int valorPadrao) {
    std::string entrada;
    std::cout << descricao << " (padrao " << valorPadrao << "): ";

    if (!std::getline(std::cin, entrada)) {
        return valorPadrao;
    }

    if (entrada.empty()) {
        std::cout << "Usando " << valorPadrao << ".\n";
        return valorPadrao;
    }

    try {
        std::size_t caracteresProcessados = 0;
        int valor = std::stoi(entrada, &caracteresProcessados);
        if (caracteresProcessados == entrada.size()) {
            return valor;
        }
    } catch (const std::invalid_argument&) {
    } catch (const std::out_of_range&) {
    }

    std::cout << "Entrada invalida. Usando " << valorPadrao << ".\n";
    return valorPadrao;
}

int main() {
    const std::string nomeArquivo = "dados.txt";
    std::cout << "Configure os valores da simulacao:\n";

    int valorInicial = lerInteiro("Valor inicial", 100);
    int incrementoP1 = lerInteiro("Incremento do Proc1", 50);
    int incrementoP2 = lerInteiro("Incremento do Proc2", 30);

    executarSemSincronizacao(nomeArquivo, valorInicial, incrementoP1, incrementoP2);
    executarComSincronizacao(nomeArquivo, valorInicial, incrementoP1, incrementoP2);
    return 0;
}
