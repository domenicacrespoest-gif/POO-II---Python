
from datetime import date
ARCHIVO_MOVIMIENTOS = "movimientos.txt"
class Cuenta:
  def __init__(self, titular, saldo=0.0):
    self.titular = titular
    self.saldo = saldo
  def depositar(self, monto):
    if monto_valido(monto):
      self.saldo += monto
      registrar_movimiento("DEPOSITO", monto, self.saldo)
      return True
    return False
  def retirar(self, monto):
    if monto_valido(monto) and monto <= self.saldo:
      self.saldo -= monto
      registrar_movimiento("RETIRO", monto, self.saldo)
      return True
    return False
def monto_valido(monto):
  return monto > 0
def registrar_movimiento(tipo, monto, saldo):
  with open(ARCHIVO_MOVIMIENTOS, "a", encoding="utf-8") as archivo:
    archivo.write(f"{date.today()},{tipo},{monto},{saldo:.2f}\n")


def leer_entero(mensaje):
  while True:
    try:
      return int(input(mensaje))
    except ValueError:
      print("Error: ingrese un valor entero.")


def leer_float(mensaje):
  while True:
    try:
      return float(input(mensaje))
    except ValueError:
      print("Error: ingrese un número válido.")


def leer_texto(mensaje):
  while True:
    texto = input(mensaje).strip()
    if texto == "":
      print("Error: no puedes dejar el campo vacío.")
    elif "," in texto:
      print("Error: no se pueden poner comas.")
    else:
      return texto


def main():
  cuenta1 = Cuenta("Dome", 5)

  while True:
    print("\n1. Consultar saldo")
    print("2. Depositar monto")
    print("3. Retirar monto")
    print("4. Salir")

    opcion = input("Opción: ").strip()

    if opcion == "1":
      print(f"Titular: {cuenta1.titular} | Saldo: ${cuenta1.saldo:.2f}")

    elif opcion == "2":
      monto = leer_float("Ingrese el monto a depositar: ")
      if cuenta1.depositar(monto):
        print("Se registró con éxito.")
      else:
        print("Error: el monto debe ser mayor a 0.")

    elif opcion == "3":
      monto = leer_float("Ingrese el monto a retirar: ")
      if cuenta1.retirar(monto):
        print("El retiro se hizo con éxito.")
      else:
        print("Error: monto inválido o saldo insuficiente.")

    elif opcion == "4":
      print("Saliendo...")
      break

    else:
      print("Ingrese un número del 1 al 4.")


if __name__ == "__main__":
  main()


