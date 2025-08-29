from datetime import datetime

class Logger:
    def write(self, msg): print(msg)

class TimeDecorator(Logger):
    def __init__(self, inner): self.inner = inner
    def write(self, msg): self.inner.write(f"{datetime.now():%H:%M:%S} | {msg}")

if __name__ == "__main__":
    base = Logger()
    decorado = TimeDecorator(base)
    base.write("mensaje simple")
    decorado.write("mensaje con hora")
