import csv
import random
from pathlib import Path

ARQUIVO_FREQUENCIAS = Path("frequencias_autorizadas.txt")
ARQUIVO_SAIDA = Path("canais.csv")

FREQ_MIN_MHZ = 400.0
FREQ_MAX_MHZ = 470.0


def carregar_frequencias():
    """Lê e valida a lista de frequências fornecida pelo usuário."""
    if not ARQUIVO_FREQUENCIAS.exists():
        print("Não encontrei frequencias_autorizadas.txt.")
        print("Crie esse arquivo e coloque uma frequência em MHz por linha.")
        return []

    frequencias = []

    with ARQUIVO_FREQUENCIAS.open("r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            texto = linha.strip().replace(",", ".")

            # Ignora linhas vazias e comentários iniciados por #
            if not texto or texto.startswith("#"):
                continue

            try:
                frequencia = float(texto)
            except ValueError:
                print("Linha {} ignorada: valor inválido.".format(numero_linha))
                continue

            if FREQ_MIN_MHZ <= frequencia <= FREQ_MAX_MHZ:
                frequencias.append(frequencia)
            else:
                print(
                    "Linha {} ignorada: fora da faixa do equipamento."
                    .format(numero_linha)
                )

    # Remove duplicatas e ordena os valores
    return sorted(set(frequencias))


def gerar_canais(frequencias, quantidade):
    """Escolhe frequências distintas somente da lista carregada."""
    if quantidade < 1:
        print("A quantidade deve ser pelo menos 1.")
        return []

    if quantidade > len(frequencias):
        print(
            "Você pediu {} canais, mas há apenas {} frequências válidas."
            .format(quantidade, len(frequencias))
        )
        return []

    escolhidas = random.sample(frequencias, quantidade)
    return sorted(escolhidas)


def exportar_csv(frequencias):
    """Salva um CSV com colunas comuns em listas de canais."""
    cabecalho = [
        "Location", "Name", "Frequency", "Duplex", "Offset", "Tone",
        "rToneFreq", "cToneFreq", "DtcsCode", "DtcsPolarity",
        "Mode", "TStep", "Skip", "Comment", "URCALL", "RPT1CALL",
        "RPT2CALL"
    ]

    with ARQUIVO_SAIDA.open(
        "w", newline="", encoding="utf-8"
    ) as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(cabecalho)

        for numero, frequencia in enumerate(frequencias, start=1):
            escritor.writerow([
                numero,
                "SIM{:02d}".format(numero),
                "{:.6f}".format(frequencia),
                "",                 # Duplex: não definido
                "0.000000",         # Offset
                "",                 # Tone: não definido
                "88.5",
                "88.5",
                "023",
                "NN",
                "FM",
                "12.50",
                "",
                "Simulacao; verificar plano e equipamento",
                "",
                "",
                ""
            ])

    print("CSV criado: {}".format(ARQUIVO_SAIDA.resolve()))


def main():
    frequencias = carregar_frequencias()

    if not frequencias:
        print("Nenhuma frequência válida foi carregada.")
        return

    print("\nFrequências disponíveis: {}".format(len(frequencias)))
    for frequencia in frequencias:
        print("  {:.6f} MHz".format(frequencia))

    try:
        quantidade = int(input("\nQuantos canais deseja sortear? "))
    except ValueError:
        print("Digite um número inteiro.")
        return

    canais = gerar_canais(frequencias, quantidade)

    if not canais:
        return

    print("\nCanais sorteados:")
    for numero, frequencia in enumerate(canais, start=1):
        print("{:02d}: {:.6f} MHz".format(numero, frequencia))

    resposta = input("\nSalvar em canais.csv? (s/n): ").strip().lower()
    if resposta == "s":
        exportar_csv(canais)
    else:
        print("Não foi criado nenhum arquivo.")


if __name__ == "__main__":
    main()
