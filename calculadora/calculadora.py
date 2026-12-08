def suma(a,b):
   return a+b

def resta (a,b):
  return a-b

def multiplicar(a,b):
   return a*b

def dividir(a,b):
    if b==0:
        raise ValueError("No se puede dividir para cero")
    return a/b

if __name__ == "__main__":
    print("Calculadora Git")
    print(f"suma(2,3) = {suma(2,3)}")
    print(f"resta(5,2) = {resta(5,2)}")
    print(f"multiplicar(3,4) = {multiplicar(3,4)}")
    print(f"dividir(10,2) = {dividir(10,2)}") 