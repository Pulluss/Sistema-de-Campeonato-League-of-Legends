# ============================================================
# ARA0066 – Paradigmas de Linguagens de Programação em Python
# Trabalho Avaliativo: Sistema de Campeonato League of Legends (POO)
# Professor: Fausto Feitosa
# Aluno: Paulo Gabriel Buarque Lins de Santana
# Matrícula: 202502561156
# Versão do Python: 3.12
# ============================================================

# Classe base (superclasse)
class Participante:
    def __init__(self, nome, time, funcao):
        # Atributos comuns a todos os participantes do campeonato
        self.nome = nome
        self.time = time
        self.funcao = funcao

    # Método que exibe informações básicas do participante
    def exibir_info(self):
        print(f"Nome: {self.nome} | Time: {self.time} | Função: {self.funcao}")


# Subclasse Jogador herda de Participante (herança)
class Jogador(Participante):
    def __init__(self, nome, time, funcao, campeao):
        # Usa o construtor da superclasse para inicializar os atributos comuns
        super().__init__(nome, time, funcao)
        # Atributo específico da subclasse Jogador
        self.campeao = campeao

    # Polimorfismo: sobrescreve o método exibir_info()
    def exibir_info(self):
        print(f"[JOGADOR] Nome: {self.nome} | Time: {self.time} | Função: {self.funcao} | Campeão: {self.campeao}")


# Subclasse Técnico herda de Participante
class Tecnico(Participante):
    def __init__(self, nome, time, funcao, experiencia):
        super().__init__(nome, time, funcao)
        # Atributo específico de Técnico
        self.experiencia = experiencia

    # Sobrescrita do método exibir_info (polimorfismo)
    def exibir_info(self):
        print(f"[TÉCNICO] Nome: {self.nome} | Time: {self.time} | Função: {self.funcao} | Experiência: {self.experiencia} anos")


# Subclasse Árbitro herda de Participante
class Arbitro(Participante):
    def __init__(self, nome, time, funcao, regiao):
        super().__init__(nome, time, funcao)
        # Atributo adicional da subclasse Árbitro
        self.regiao = regiao

    # Sobrescrita do método exibir_info
    def exibir_info(self):
        print(f"[ÁRBITRO] Nome: {self.nome} | Função: {self.funcao} | Região: {self.regiao}")


# Classe que representa o Campeonato — relação de agregação
class Campeonato:
    def __init__(self, nome):
        self.nome = nome
        # Lista que armazena vários objetos do tipo Participante (ou subclasses)
        self.participantes = []

    # Método para adicionar participantes ao campeonato
    def adicionar(self, participante):
        self.participantes.append(participante)

    # Método para remover participante pelo nome
    def remover(self, nome):
        for p in self.participantes:
            if p.nome.lower() == nome.lower():
                self.participantes.remove(p)
                print(f"Participante '{nome}' removido.")
                return
        # Caso o nome não seja encontrado
        print(f"Participante '{nome}' não encontrado.")

    # Método que lista todos os participantes chamando o método exibir_info() de cada um
    def listar(self):
        print(f"\n🏆 Campeonato: {self.nome}")
        print("-" * 60)
        for p in self.participantes:
            # Aqui ocorre o polimorfismo: cada classe mostra as infos à sua maneira
            p.exibir_info()
        print("-" * 60)


# ---------------------- BLOCO PRINCIPAL ----------------------
if __name__ == "__main__":
    # Criação do campeonato
    c = Campeonato("Mundial de LoL 2025")

    # Lista de 10 participantes (jogadores, técnicos e árbitros)
    participantes = [
        Jogador("Faker", "T1", "Mid", "Azir"),
        Jogador("Doran", "T1", "Top", "Ambessa"),
        Jogador("Oner", "T1", "Jungle", "Lee Sin"),
        Jogador("Keria", "T1", "Suporte", "Rakan"),
        Jogador("Gamayusi", "T1", "ADC", "Miss Fortune"),
        Jogador("Caps", "G2", "Mid", "LeBlanc"),
        Tecnico("kkOma", "T1", "Coach", 10),
        Tecnico("Score", "Gen.G", "Coach", 6),
        Arbitro("Pedro", "—", "Juiz", "Brasil"),
        Arbitro("Lucas", "—", "Juiz", "Coreia"),
    ]

    # Adiciona todos os participantes ao campeonato
    for p in participantes:
        c.adicionar(p)

    # Lista todos os participantes do campeonato
    c.listar()

    # Remove um participante pelo nome
    c.remover("Caps")

    # Lista novamente para confirmar a remoção
    c.listar()
