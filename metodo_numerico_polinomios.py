# from separar_elementos import separar

def separar(funcion):
    elementos = {}
    numero = 0
    for elemento in range(len(funcion)):
        elementos[numero] = [str(funcion[numero])]
        numero += 1
    return elementos

# funcion = input('Ingresa la funcion: ')
funcion = 'x**3-2*x+3'
# funcion = separar(funcion)
# punto_inicial = int(input('Ingresa el punto inicial: '))
# error_aceptable = float(input('Ingrese el error aceptable: '))

xi = 1
# operaciones = ['+', '-', '*', '/', '*'
# elementos = separar(funcion)
print(funcion)
funcion = funcion.replace('x', str(xi))
print(funcion)
operacion = eval(funcion)
print(operacion)
        