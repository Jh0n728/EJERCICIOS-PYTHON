#Pide un numero al usuario y genera su tabla de multiplicar del 1 al 10

numero=int(input("Ingrese numero para saber la tabla: "))

for i in range(1,10,1):
    resultado= numero*i
    print(numero, "x",i, "=", resultado,)
    
