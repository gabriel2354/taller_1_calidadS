from abc import ABC, abstractmethod

class Ingestor(ABC):
    def run(self, path):
        contenido = self.cargar(path)
        datos = self.parsear(contenido)
        self.guardar(datos)

    def cargar(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    @abstractmethod
    def parsear(self, text): ...

    def guardar(self, datos):
        print("Guardando:", datos)

class IngestorCSV(Ingestor):
    def parsear(self, text):
        lineas = [l.split(",") for l in text.strip().splitlines()]
        return [{"id": int(i), "nombre": n} for i, n in lineas[1:]]

if __name__ == "__main__":
    sample = "id,nombre\n1,Ana\n2,Luis\n"
    with open("tmp.csv", "w", encoding="utf-8") as f:
        f.write(sample)
    IngestorCSV().run("tmp.csv")
