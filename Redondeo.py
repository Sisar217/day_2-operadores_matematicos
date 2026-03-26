num1 = float(input('Ingresa un número: '))
num2 = float(input('Ingresa otro número: '))
print(f'Vamos a dividir {num1} entre {num2}')
redondeo = int(input('¿A cuántos decimales lo quieres redondear? '))
redondeo = round(num1 / num2, redondeo) #"round" es la palabra restringida para "redondear".
print('El resultado es {}'.format(redondeo)) #"round" también se puede usar dentro del "print"