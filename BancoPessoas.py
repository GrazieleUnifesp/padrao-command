import sys
from abc import ABC, abstractmethod


class Pessoa:
    def __init__(self, id: int, nome: str):
        self.id = id
        self.nome = nome

    def __str__(self):
        return f"[{self.id}] {self.nome}"


class Command(ABC):
    @abstractmethod
    def executar(self, args):
        pass


class NewCommand(Command):
    def __init__(self, banco):
        self.banco = banco

    def executar(self, args):
        id, nome = int(args[0]), " ".join(args[1:])
        self.banco[id] = Pessoa(id, nome)
        print(f"Criado: {self.banco[id]}")


class DeleteCommand(Command):
    def __init__(self, banco):
        self.banco = banco

    def executar(self, args):
        id = int(args[0])
        if id in self.banco:
            del self.banco[id]
            print(f"Removido id={id}")
        else:
            print(f"id={id} não encontrado")


class AllCommand(Command):
    def __init__(self, banco):
        self.banco = banco

    def executar(self, args):
        for p in self.banco.values():
            print(p)


class GetCommand(Command):
    def __init__(self, banco):
        self.banco = banco

    def executar(self, args):
        id = int(args[0])
        print(self.banco.get(id, f"id={id} não encontrado"))


# --- setup ---

banco = {}

comandos = {
    "new":    NewCommand(banco),
    "delete": DeleteCommand(banco),
    "all":    AllCommand(banco),
    "get":    GetCommand(banco),
}

args = sys.argv[1:]
cmd = comandos.get(args[0])
if cmd:
    cmd.executar(args[1:])
else:
    print(f"Comando desconhecido: {args[0]}")
