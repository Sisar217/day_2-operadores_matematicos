#Para el proyecto es necesario crear un programa que calcule el 13% de comisión de las ventas de los empleados de una empresa X.
nombre = input("Introduzca su nombre: ")
ventas = float(input("Introduzca el monto de sus ventas: "))
comision = round((ventas*0.13),2) #la comisión sobre ventas en la empresa es del 13%.
print(f'Muchas gracias, {nombre}. Su comisión es de: ${comision}')