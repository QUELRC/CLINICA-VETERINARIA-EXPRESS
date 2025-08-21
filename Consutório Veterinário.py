class Animal:
    def __init__(self, nome, idade, especie):
        self._nome = nome
        self._idade = idade
        self._especie = especie

    def emitir_som(self):
        return "Som genérico de animal"

    def __str__(self):
        return f"{self._nome} ({self._especie}), {self._idade} anos"


class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade, especie="Cachorro")
        self.raca = raca

    def emitir_som(self):
        return "Au Au!"

    def __str__(self):
        return f"{self._nome} (Cachorro da raça {self.raca}), {self._idade} anos"


class Gato(Animal):
    def __init__(self, nome, idade, cor):
        super().__init__(nome, idade, especie="Gato")
        self.cor = cor

    def emitir_som(self):
        return "Miau!"

    def __str__(self):
        return f"{self._nome} (Gato de cor {self.cor}), {self._idade} anos"


class Passaro(Animal):  
    def __init__(self, nome, idade, tipo):
        super().__init__(nome, idade, especie="Pássaro")
        self.tipo = tipo

    def emitir_som(self):
        return "Piu Piu!"

    def __str__(self):
        return f"{self._nome} (Pássaro da espécie {self.tipo}), {self._idade} anos"


class Coelho(Animal):  
    def __init__(self, nome, idade, cor):
        super().__init__(nome, idade, especie="Coelho")
        self.cor = cor

    def emitir_som(self):
        return "Sniff Sniff!"

    def __str__(self):
        return f"{self._nome} (Coelho de cor {self.cor}), {self._idade} anos"


class Papagaio(Animal):  
    def __init__(self, nome, idade, fala):
        super().__init__(nome, idade, especie="Papagaio")
        self.fala = fala

    def emitir_som(self):
        return f"Papagaio diz: {self.fala}"

    def __str__(self):
        return f"{self._nome} (Papagaio que fala '{self.fala}'), {self._idade} anos"


class Cliente:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)

    def listar_animais(self):
        if not self.animais:
            return "Este cliente não possui animais cadastrados."
        else:
            lista_animais = "\n".join([str(animal) for animal in self.animais])
            return f"Animais de {self.nome}:\n{lista_animais}"

    def __str__(self):
        return f"Cliente: {self.nome}, Telefone: {self.telefone}"


class Consulta:
    def __init__(self, animal, data, motivo):
        self.animal = animal
        self.data = data
        self.motivo = motivo

    def __str__(self):
        return f"Consulta: {self.animal._nome} em {self.data} por {self.motivo}"


class ClinicaVeterinaria:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.consultas = []

    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def agendar_consulta(self, consulta):
        self.consultas.append(consulta)

    def listar_consultas(self):
        if not self.consultas:
            return "Não há consultas agendadas."
        else:
            lista_consultas = "\n".join([str(consulta) for consulta in self.consultas])
            return f"Consultas agendadas:\n{lista_consultas}"

    def listar_clientes(self):
        if not self.clientes:
            return "Não há clientes cadastrados."
        else:
            lista_clientes = "\n".join([str(cliente) for cliente in self.clientes])
            return f"Clientes cadastrados:\n{lista_clientes}"

    def buscar_cliente(self, nome_cliente):
        for cliente in self.clientes:
            if cliente.nome == nome_cliente:
                return cliente
        return None


# Instância da clínica
clinica = ClinicaVeterinaria("Amigo Fiel")


# Funções interativas
def cadastrar_novo_cliente():
    nome = input("Digite o nome do cliente: ")
    telefone = input("Digite o telefone do cliente: ")
    cliente = Cliente(nome, telefone)
    clinica.cadastrar_cliente(cliente)
    print(f"Cliente {nome} cadastrado com sucesso!")


def cadastrar_novo_animal():
    nome_cliente = input("Digite o nome do cliente que será associado ao animal: ")
    cliente = clinica.buscar_cliente(nome_cliente)
    if not cliente:
        print("Cliente não encontrado.")
        return

    tipo_animal = input("Digite o tipo do animal (cachorro, gato, passaro, coelho, papagaio): ").lower()
    nome_animal = input("Digite o nome do animal: ")
    idade_animal = int(input("Digite a idade do animal: "))

    if tipo_animal == "cachorro":
        raca = input("Digite a raça do cachorro: ")
        animal = Cachorro(nome_animal, idade_animal, raca)
    elif tipo_animal == "gato":
        cor = input("Digite a cor do gato: ")
        animal = Gato(nome_animal, idade_animal, cor)
    elif tipo_animal == "passaro":
        tipo = input("Digite o tipo do pássaro: ")
        animal = Passaro(nome_animal, idade_animal, tipo)
    elif tipo_animal == "coelho":
        cor = input("Digite a cor do coelho: ")
        animal = Coelho(nome_animal, idade_animal, cor)
    elif tipo_animal == "papagaio":
        fala = input("Digite o que o papagaio sabe falar: ")
        animal = Papagaio(nome_animal, idade_animal, fala)
    else:
        print("Tipo de animal inválido.")
        return

    cliente.adicionar_animal(animal)
    print(f"Animal {nome_animal} cadastrado para o cliente {nome_cliente}!")


def agendar_nova_consulta():
    nome_cliente = input("Digite o nome do cliente para agendar a consulta: ")
    cliente = clinica.buscar_cliente(nome_cliente)
    if not cliente:
        print("Cliente não encontrado.")
        return

    if not cliente.animais:
        print("Este cliente não possui animais cadastrados.")
        return

    print("Animais cadastrados para este cliente:")
    for i, animal in enumerate(cliente.animais):
        print(f"{i + 1}. {animal}")

    try:
        escolha = int(input("Digite o número do animal para a consulta: ")) - 1
        animal = cliente.animais[escolha]
    except (ValueError, IndexError):
        print("Opção inválida.")
        return

    data = input("Digite a data da consulta (AAAA-MM-DD): ")
    motivo = input("Digite o motivo da consulta: ")
    consulta = Consulta(animal, data, motivo)
    clinica.agendar_consulta(consulta)
    print("Consulta agendada com sucesso!")


def listar_animais_cliente():
    nome_cliente = input("Digite o nome do cliente para listar os animais: ")
    cliente = clinica.buscar_cliente(nome_cliente)
    if not cliente:
        print("Cliente não encontrado.")
        return
    print(cliente.listar_animais())


def emitir_som_animal():
    nome_cliente = input("Digite o nome do cliente: ")
    cliente = clinica.buscar_cliente(nome_cliente)
    if not cliente:
        print("Cliente não encontrado.")
        return

    if not cliente.animais:
        print("Este cliente não possui animais cadastrados.")
        return

    print("Animais cadastrados:")
    for i, animal in enumerate(cliente.animais):
        print(f"{i + 1}. {animal}")

    try:
        escolha = int(input("Digite o número do animal para ouvir o som: ")) - 1
        animal = cliente.animais[escolha]
    except (ValueError, IndexError):
        print("Opção inválida.")
        return

    print(f"O {animal._especie} {animal._nome} faz: {animal.emitir_som()}")


def executar_acao(opcao):
    if opcao == "1":
        cadastrar_novo_cliente()
    elif opcao == "2":
        cadastrar_novo_animal()
    elif opcao == "3":
        agendar_nova_consulta()
    elif opcao == "4":
        print(clinica.listar_clientes())
    elif opcao == "5":
        print(clinica.listar_consultas())
    elif opcao == "6":
        listar_animais_cliente()
    elif opcao == "7":
        emitir_som_animal()
    elif opcao == "0":
        print("Saindo do programa...")
        return False
    else:
        print("Opção inválida. Tente novamente.")
    return True


# Menu interativo
def mostrar_menu():
    print("\n--- Menu Clínica Veterinária ---")
    print("1. Cadastrar novo cliente")
    print("2. Cadastrar novo animal para um cliente")
    print("3. Agendar consulta")
    print("4. Listar clientes")
    print("5. Listar consultas")
    print("6. Listar animais de um cliente")
    print("7. Emitir som de um animal")  # 🔥 NOVA OPÇÃO
    print("0. Sair")


# Loop principal
continuar = True
while continuar:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")
    continuar = executar_acao(opcao)


