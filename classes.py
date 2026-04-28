class Jogador:
    def __init__(self, nome, nickname, turma):
        self.nome = nome
        self.nickname = nickname
        self.turma = turma

    def exibir_dados(self):
        return f"{self.nome} ({self.nickname}) - {self.turma}"


class Equipe:
    def __init__(self, nome, jogo):
        self.nome = nome
        self.jogo = jogo
        self.jogadores = []

    def adicionar_jogador(self, jogador):
        if len(self.jogadores) >= 5:
            return False, "A equipe já tem 5 jogadores."

        if jogador in self.jogadores:
            return False, "Esse jogador já está nessa equipe."

        self.jogadores.append(jogador)
        return True, "Jogador adicionado à equipe com sucesso!"

    def remover_jogador(self, nickname):
        jogador = self.buscar_jogador(nickname)

        if jogador is None:
            return False, "Jogador não encontrado nessa equipe."

        self.jogadores.remove(jogador)
        return True, "Jogador removido da equipe com sucesso!"

    def buscar_jogador(self, nickname):
        for jogador in self.jogadores:
            if jogador.nickname.lower() == nickname.lower():
                return jogador
        return None

    def quantidade_jogadores(self):
        return len(self.jogadores)

    def exibir_resumo(self):
        return f"{self.nome} ({self.jogo}) - {self.quantidade_jogadores()} jogadores"

    def exibir_jogadores(self):
        if len(self.jogadores) == 0:
            return "Nenhum jogador cadastrado nessa equipe."

        texto = f"Equipe: {self.nome} | Jogo: {self.jogo}\nJogadores:"

        for jogador in self.jogadores:
            texto += f"\n- {jogador.exibir_dados()}"

        return texto


class Campeonato:
    def __init__(self):
        self.jogadores = []
        self.equipes = []

    def cadastrar_jogador(self, nome, nickname, turma):
        if self.buscar_jogador(nickname) is not None:
            return False, "Já existe um jogador com esse nickname."

        jogador = Jogador(nome, nickname, turma)
        self.jogadores.append(jogador)
        return True, "Jogador cadastrado com sucesso!"

    def cadastrar_equipe(self, nome, jogo):
        equipe = Equipe(nome, jogo)
        self.equipes.append(equipe)
        return True, "Equipe cadastrada com sucesso!"

    def buscar_jogador(self, nickname):
        for jogador in self.jogadores:
            if jogador.nickname.lower() == nickname.lower():
                return jogador
        return None

    def buscar_equipe_do_jogador(self, nickname):
        for equipe in self.equipes:
            jogador = equipe.buscar_jogador(nickname)
            if jogador is not None:
                return equipe
        return None

    def adicionar_jogador_em_equipe(self, numero_jogador, numero_equipe):
        if numero_jogador < 1 or numero_jogador > len(self.jogadores):
            return False, "Jogador inválido."

        if numero_equipe < 1 or numero_equipe > len(self.equipes):
            return False, "Equipe inválida."

        jogador = self.jogadores[numero_jogador - 1]
        equipe = self.equipes[numero_equipe - 1]
        equipe_atual = self.buscar_equipe_do_jogador(jogador.nickname)

        if equipe_atual is not None:
            return False, f"Esse jogador já está na equipe {equipe_atual.nome}."

        return equipe.adicionar_jogador(jogador)

    def remover_jogador_de_equipe(self, numero_equipe, nickname):
        if numero_equipe < 1 or numero_equipe > len(self.equipes):
            return False, "Equipe inválida."

        equipe = self.equipes[numero_equipe - 1]
        return equipe.remover_jogador(nickname)

    def listar_jogadores(self):
        return self.jogadores

    def listar_equipes(self):
        return self.equipes
