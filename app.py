#print("Listo para trabajar con python")

primer_nombre = 'Ignacio'
primer_apellido = 'Pinto'

#print(primer_nombre, primer_apellido)

numero_1 = 50
numero_2 = 1250.50

#print(numero_1)
#print(numero_2)

brands = ['ford', 'chevrolet', 'toyota']

#print(brands)

# funciones

def calcular_area_cuadrado(lado):
    area = lado * lado
    return area

print(calcular_area_cuadrado(100))

# funciones lambda
calcular_area_triangulo_lambda = lambda base, altura: (base * altura) / 2

#print(calcular_area_triangulo_lambda(100, 3))

#print('probando el autosave')

print('el area del triangulo es:',calcular_area_triangulo_lambda(200, 5))

for number in range(10, 50, 1):
    if number % 2 == 0:
        print('el numero en consola es par:', number)
    if number % 3 == 0:
        print('el numero en consola es divisible por 3:', number)

number_array = [10, 15, 20, 35, 44, 8]

def array_multiplicar_por_num(array, numero):
    return [element * numero for element in array]

print(array_multiplicar_por_num(number_array, 5));

def lista_multiplicar(numero):
    return numero *5

lista_numeros = [10, 5, 23, 55, 150, 23, 78, 9, 159, 23560]

nueva_lista = list(map(lista_multiplicar, lista_numeros))

print(nueva_lista)