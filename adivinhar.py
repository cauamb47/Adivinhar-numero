"""
Number Guessing Game em Python.

Regras:
- O computador escolhe um número aleatório dentro de um intervalo.
- O jogador tenta adivinhar.

- A dificuldade define quantas tentativas o jogador tem.
"""

import random

def escolher_intervalo():
    """Retorna os limites inferior e superior do intervalo escolhido pelo jogador."""
    while True:
        try:
            print("Escolha o intervalo do jogo. Pressione Enter para usar o padrão (1 a 100).")
            entrada = input("Digite no formato min,max ou pressione Enter: ").strip()

            if entrada == "":
                return 1, 100

            partes = entrada.split(",")
            if len(partes) != 2:
                raise ValueError("Use o formato min,max")

            a = int(partes[0].strip())
            b = int(partes[1].strip())

            if a >= b:
                raise ValueError("O número inicial deve ser menor que o final")

            return a, b

        except ValueError as e:
            print(f"Entrada inválida: {e}. Tente novamente.\n")


def escolher_dificuldade():
    """Retorna o número de tentativas com base na dificuldade escolhida."""
    opcoes = {
        "facil": 12,
        "medio": 8,
        "dificil": 5
    }

    while True:
        escolha = input("Escolha a dificuldade (facil, medio, dificil) [medio]: ").strip().lower()

        if escolha == "":
            escolha = "medio"

        if escolha in opcoes:
            return opcoes[escolha]

        print("Opção inválida. Digite: facil, medio ou dificil.\n")


def pedir_palpite(tentativa_atual, total_tentativas, inferior, superior):
    """Solicita e valida um palpite do usuário."""
    while True:
        try:
            texto = input(f"Tentativa {tentativa_atual}/{total_tentativas} — Digite um número entre {inferior} e {superior}: ")
            palpite = int(texto.strip())

            if palpite < inferior or palpite > superior:
                raise ValueError(f"Seu palpite deve estar entre {inferior} e {superior}")

            return palpite

        except ValueError as e:
            print(f"Entrada inválida: {e}. Tente novamente.\n")


def jogar_uma_rodada():
    """Executa uma rodada completa do jogo."""
    inferior, superior = escolher_intervalo()
    total_tentativas = escolher_dificuldade()
    secreto = random.randint(inferior, superior)

    print(f"\nCerto! Escolhi um número entre {inferior} e {superior}.")
    print(f"Você tem {total_tentativas} tentativas.\n")

    for tentativa in range(1, total_tentativas + 1):
        palpite = pedir_palpite(tentativa, total_tentativas, inferior, superior)

        if palpite == secreto:
            print(f"\nParabéns! Você acertou! O número era {secreto}.")
            print(f"Você usou {tentativa} tentativa(s).")
            return True

        elif palpite < secreto:
            print("MAIOR!")
        else:
            print("MENOR!")

        if tentativa < total_tentativas:
            print(f"Tentativas restantes: {total_tentativas - tentativa}\n")

    print(f"\nAcabaram as tentativas! O número correto era {secreto}.\n")
    return False


def main():
    print("=== Number Guessing Game ===")

    while True:
        jogar_uma_rodada()

        continuar = input("Deseja jogar novamente? (s/n) [n]: ").strip().lower()
        if continuar != "s":
            print("\nObrigado por jogar! Até a próxima.")
            break


if __name__ == "__main__":
    main()
