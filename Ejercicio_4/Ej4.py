salario_base= int(input("ingresa el salario:"))
Año_de_antiguedad= int(input("ingresa el año:"))
bono1= float(0.20)
bono2= float(0.10)
bono3= float(0.05)
if salario_base >= 2500  or Año_de_antiguedad >= 10:
    print("resibe un bono:",bono1)
    print("resibe un bono de:", bono3)
if salario_base >=500 or Año_de_antiguedad >= 5:
    print(" resibe un bono de :", bono2)

