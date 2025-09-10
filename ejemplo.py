from os import system
system("cls")

def factorial(n:int)->int:
    #condicion de termino
    if n==0:
        return 1
    
    return n*factorial(n-1)




num=int(input("Ingrese un número:"))
print("El factorial es:",factorial(num))

    