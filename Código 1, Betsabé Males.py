print("Modelado eléctrico")
print()
print("Betsabé Males")
print("15/06/2026")
print("Versión Github",")

# Entrada de datos
p = float(input("Ingrese la potencia (en kW): ")) #p es potencia
t = float(input("Ingrese el tiempo (en horas): ")) #t es tiempo

if p<=0 :
    print("Error la potencia debe ser superior a 0")
elif t<=0 :
    print("Error el tiempo debe ser positivo")
else :

    c = p * t #c es consumo

#Condicionales del resultado
    if c<=10 :
        print("Consumo bajo")
    elif c<=30 :
        print("Consumo moderado")
    else :
        print("Consumo alto")
