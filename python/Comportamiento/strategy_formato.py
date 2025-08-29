from abc import ABC, abstractmethod

data = [{"id": 1, "nombre": "Ana"}, {"id": 2, "nombre": "Luis"}]

class Formatter(ABC):
    @abstractmethod
    def render(self, rows): ...

class Plain(Formatter):
    def render(self, rows):
        return "\n".join(f"{r['id']} - {r['nombre']}" for r in rows)

class Csv(Formatter):
    def render(self, rows):
        head = "id,nombre"
        body = "\n".join(f"{r['id']},{r['nombre']}" for r in rows)
        return head + "\n" + body

class Json(Formatter):
    def render(self, rows):
        import json
        return json.dumps(rows, ensure_ascii=False)

def demo(fmt: Formatter):
    print(fmt.render(data)); print("-----")

if __name__ == "__main__":
    demo(Plain()); demo(Csv()); demo(Json())
