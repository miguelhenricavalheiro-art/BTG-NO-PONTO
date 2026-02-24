"""Jogo da Velha em modo terminal.

Execute com:
    python3 jogo_da_velha.py
"""

from typing import List


def criar_tabuleiro() -> List[str]:
    return [" "] * 9


def exibir_tabuleiro(tabuleiro: List[str]) -> None:
    print("\n")
    for linha in range(3):
        inicio = linha * 3
        print(" " + " | ".join(tabuleiro[inicio : inicio + 3]))
        if linha < 2:
            print("---+---+---")
    print("\n")


def exibir_posicoes() -> None:
    posicoes = [str(i) for i in range(1, 10)]
    print("Escolha uma posição usando os números abaixo:")
    for linha in range(3):
        inicio = linha * 3
        print(" " + " | ".join(posicoes[inicio : inicio + 3]))
        if linha < 2:
            print("---+---+---")
    print()


def jogada_valida(tabuleiro: List[str], posicao: int) -> bool:
    return 1 <= posicao <= 9 and tabuleiro[posicao - 1] == " "


def verificar_vencedor(tabuleiro: List[str], jogador: str) -> bool:
    combinacoes = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    return any(all(tabuleiro[i] == jogador for i in combo) for combo in combinacoes)


def tabuleiro_cheio(tabuleiro: List[str]) -> bool:
    return all(casa != " " for casa in tabuleiro)


def alternar_jogador(jogador_atual: str) -> str:
    return "O" if jogador_atual == "X" else "X"


def ler_posicao(jogador: str) -> int:
    while True:
        entrada = input(f"Jogador {jogador}, informe a posição (1-9): ").strip()
        if not entrada.isdigit():
            print("Entrada inválida. Digite apenas números de 1 a 9.")
            continue
        return int(entrada)


def jogar() -> None:
    tabuleiro = criar_tabuleiro()
    jogador_atual = "X"

    print("=== Jogo da Velha ===")
    exibir_posicoes()

    while True:
        exibir_tabuleiro(tabuleiro)
        posicao = ler_posicao(jogador_atual)

        if not jogada_valida(tabuleiro, posicao):
            print("Posição inválida ou ocupada. Tente novamente.")
            continue

        tabuleiro[posicao - 1] = jogador_atual

        if verificar_vencedor(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            print(f"Parabéns! Jogador {jogador_atual} venceu! 🎉")
            break

        if tabuleiro_cheio(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("Empate! Ninguém venceu desta vez.")
            break

        jogador_atual = alternar_jogador(jogador_atual)


if __name__ == "__main__":
    jogar()
