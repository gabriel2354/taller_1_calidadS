import copy

class Perfil:
    def __init__(self, nombre, roles):
        self.nombre = nombre
        self.roles = list(roles)
    def clone(self):
        return copy.deepcopy(self)
    def __repr__(self):
        return f"Perfil({self.nombre}, roles={self.roles})"

if __name__ == "__main__":
    base = Perfil("plantilla", ["lectura"])
    admin = base.clone(); admin.nombre = "admin"; admin.roles += ["escritura", "borrar"]
    viewer = base.clone(); viewer.nombre = "viewer"
    print(base); print(admin); print(viewer)
