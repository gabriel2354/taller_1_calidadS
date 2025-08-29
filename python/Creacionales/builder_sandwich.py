class Sandwich:
    def __init__(self, pan, prote, salsa, extra):
        self.pan, self.prote, self.salsa, self.extra = pan, prote, salsa, extra
    def __repr__(self):
        return f"Sandwich(pan={self.pan}, prote={self.prote}, salsa={self.salsa}, extra={self.extra})"

class SandwichBuilder:
    def __init__(self):
        self._pan = "blanco"
        self._prote = "pollo"
        self._salsa = "mayonesa"
        self._extra = []
    def con_pan(self, p): self._pan = p; return self
    def con_prote(self, p): self._prote = p; return self
    def con_salsa(self, s): self._salsa = s; return self
    def agregar_extra(self, e): self._extra.append(e); return self
    def build(self): return Sandwich(self._pan, self._prote, self._salsa, self._extra)

if __name__ == "__main__":
    s1 = (SandwichBuilder()
          .con_pan("integral")
          .con_prote("atún")
          .agregar_extra("queso")
          .agregar_extra("pepino")
          .build())
    s2 = SandwichBuilder().con_salsa("mostaza").build()
    print(s1); print(s2)
