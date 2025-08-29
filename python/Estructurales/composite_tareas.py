class Nodo:
    def mostrar(self, nivel=0): raise NotImplementedError()

class Tarea(Nodo):
    def __init__(self, nombre): self.nombre = nombre
    def mostrar(self, nivel=0): print("  " * nivel + f"- {self.nombre}")

class Proyecto(Nodo):
    def __init__(self, nombre): self.nombre, self.hijos = nombre, []
    def agregar(self, n): self.hijos.append(n)
    def mostrar(self, nivel=0):
        print("  " * nivel + f"[{self.nombre}]")
        for h in self.hijos:
            h.mostrar(nivel + 1)

if __name__ == "__main__":
    root = Proyecto("Sprint 1")
    root.agregar(Tarea("Configurar CI"))
    mod = Proyecto("Módulo Usuarios")
    mod.agregar(Tarea("Modelo"))
    mod.agregar(Tarea("API"))
    root.agregar(mod)
    root.mostrar()
