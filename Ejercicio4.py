#Crea un algoritmo en py que ingrese 3 notas de cada modulo, al final nesesito:
#Tener el promedio final y si el promedio es mayor o igual a 61 aprobo
# si no el alumno reprobo

nota1=float(input("Ingrese su primera nota: "))
nota2=float(input("Ingrese su segunda nota: "))
nota3=float(input("Ingrese su tercera nota: "))

result_suma=nota1+nota2+nota3

promedio=result_suma/3

print("El promedio del alumno es: ",promedio)

if promedio>=61:
    print("Alumno aprobado con la nota de: ", promedio)
else:
    print("Alumno reprobado con la nota de: ", promedio)
