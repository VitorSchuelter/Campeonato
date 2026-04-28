from classes import Campeonato


def ler_numero(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        return -1


def mostrar_menu():
    print("========================================")
    print("CAMPEONATO INTERCLASSE DE E-SPORTS")
    print("========================================")
    print("1. Cadastrar jogador")
    print("2. Cadastrar equipe")
    print("3. Adicionar jogador a uma equipe")
    print("4. Listar todas as equipes")
    print("5. Listar jogadores de uma equipe")
    print("6. Buscar jogador por nickname")
    print("7. Remover jogador de uma equipe")
    print("0. Sair")
    print("========================================")


def cadastrar_jogador(campeonato):
    print("--- Cadastrar Jogador ---")
    nome = input("Nome: ").strip()
    nickname = input("Nickname: ").strip()
    turma = input("Turma: ").strip()

    if nome == "" or nickname == "" or turma == "":
        print("Preencha todos os campos.")
        return

    sucesso, mensagem = campeonato.cadastrar_jogador(nome, nickname, turma)
    print(mensagem)


def cadastrar_equipe(campeonato):
    print("--- Cadastrar Equipe ---")
    nome = input("Nome da equipe: ").strip()
    jogo = input("Jogo: ").strip()

    if nome == "" or jogo == "":
        print("Preencha todos os campos.")
        return

    sucesso, mensagem = campeonato.cadastrar_equipe(nome, jogo)
    print(mensagem)


def exibir_jogadores(campeonato):
    jogadores = campeonato.listar_jogadores()

    if len(jogadores) == 0:
        print("Nenhum jogador cadastrado.")
        return False

    print("Jogadores cadastrados:")
    for indice, jogador in enumerate(jogadores, start=1):
        print(f"{indice}. {jogador.exibir_dados()}")

    return True


def exibir_equipes(campeonato):
    equipes = campeonato.listar_equipes()

    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return False

    print("Equipes cadastradas:")
    for indice, equipe in enumerate(equipes, start=1):
        print(f"{indice}. {equipe.nome} ({equipe.jogo})")

    return True


def adicionar_jogador_equipe(campeonato):
    print("--- Adicionar Jogador a uma Equipe ---")

    if not exibir_jogadores(campeonato):
        return

    numero_jogador = ler_numero("Escolha o número do jogador: ")

    if not exibir_equipes(campeonato):
        return

    numero_equipe = ler_numero("Escolha o número da equipe: ")
    sucesso, mensagem = campeonato.adicionar_jogador_em_equipe(numero_jogador, numero_equipe)
    print(mensagem)


def listar_equipes(campeonato):
    print("--- Todas as Equipes ---")
    equipes = campeonato.listar_equipes()

    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return

    for equipe in equipes:
        print(equipe.exibir_resumo())


def listar_jogadores_equipe(campeonato):
    print("--- Jogadores da Equipe ---")

    if not exibir_equipes(campeonato):
        return

    numero_equipe = ler_numero("Escolha o número da equipe: ")
    equipes = campeonato.listar_equipes()

    if numero_equipe < 1 or numero_equipe > len(equipes):
        print("Equipe inválida.")
        return

    equipe = equipes[numero_equipe - 1]
    print(equipe.exibir_jogadores())


def buscar_jogador(campeonato):
    print("--- Buscar Jogador por Nickname ---")
    nickname = input("Digite o nickname: ").strip()
    jogador = campeonato.buscar_jogador(nickname)

    if jogador is None:
        print("Jogador não encontrado.")
        return

    equipe = campeonato.buscar_equipe_do_jogador(nickname)
    print(jogador.exibir_dados())

    if equipe is None:
        print("Equipe: ainda não está em nenhuma equipe.")
    else:
        print(f"Equipe: {equipe.nome} ({equipe.jogo})")


def remover_jogador_equipe(campeonato):
    print("--- Remover Jogador de uma Equipe ---")

    if not exibir_equipes(campeonato):
        return

    numero_equipe = ler_numero("Escolha o número da equipe: ")
    nickname = input("Digite o nickname do jogador: ").strip()
    sucesso, mensagem = campeonato.remover_jogador_de_equipe(numero_equipe, nickname)
    print(mensagem)


def executar():
    campeonato = Campeonato()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_jogador(campeonato)
        elif opcao == "2":
            cadastrar_equipe(campeonato)
        elif opcao == "3":
            adicionar_jogador_equipe(campeonato)
        elif opcao == "4":
            listar_equipes(campeonato)
        elif opcao == "5":
            listar_jogadores_equipe(campeonato)
        elif opcao == "6":
            buscar_jogador(campeonato)
        elif opcao == "7":
            remover_jogador_equipe(campeonato)
        elif opcao == "0":
            print("Encerrando o sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

        print()


if __name__ == "__main__":
    executar()
