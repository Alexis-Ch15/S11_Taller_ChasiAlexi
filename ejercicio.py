"""

#1.	Declarar el diccionario con clave y valor de los países y capitales de América Latina
print("Declarar paises y capitales en un diccionario")
paises_capitales = {"Argentina": "Buenos Aires","Bolivia": "Sucre","Brasil": "Brasilia","Chile": "Santiago",}
print(paises_capitales)

#2. Acceder a un valor del diccionario de países y capitales.
print("Acceso del valor")
print(paises_capitales['Argentina'])

#3.	Agregar un elemento al diccionario de países y capitales.
print("Agregar elemento")
paises_capitales['Peru'] = 'Lima'
print(paises_capitales)

#4.	Modificar un elemento del diccionario de países y capitales.
print("Modificar")
paises_capitales['Argentina'] = 'Quito'
print(paises_capitales)

#5.	Eliminar un elemento del diccionario de países y capitales.
print("Eliminar ")
paises_capitales.pop('Brasil')
print(paises_capitales)
#6.	Eliminar un elemento con la función pop
print("Eliminar con popitem")
paises_capitales.popitem()
print(paises_capitales)

#7.	Usando listas, asigna los valores según el índice de la lista
print("Uso de listas")
lista = ["Argentina","Bolivia","Brazil","Chile"]
diccionario = {lista[0]:"Buenos Aires",lista[1]:"Sucre",lista[2]:"Brasilia",lista[3]:"Santiago"}
print (diccionario)
#8.	Acceder un elemento en concreto por el índice y por la clave:
#indice
print("Acceso por indice y clave")
print(diccionario[lista[1]])
print(diccionario['Argentina'])
#clave
for values in diccionario.values():
    print(values)

#9.	Crear el diccionario jugador con diferentes tipos de datos: nombre, apellido, edad, partidosJugados, partidosGanados
print("Jugadores")
jugadores={"nombre": "Alexis","apellido":"Chasi","edad": 19,"partidosJugados": 4, "partidosGanados":2}
print(jugadores)

#10. Agregar una clave-valor , con valores de tipo lista: detalle de los años
print("Valor lista")
jugadores["detalleAnios"] = [2020,2022,2025]
print(jugadores)

#11. Agregar una clave-valor, con valor de tipo diccionario puede contener otro diccionario
print("diccionaro anidado")
jugadores["detalleanios"] = {"temporadas":[2020, 2021, 2022, 2023, 2024] }
print(jugadores)

#12.	Consultar las claves del diccionario: keys()
print("keys")
for keys in jugadores.keys():
    print(keys)
#13.	Consultar los valores del diccionario: values()
print("values")

for values in jugadores.values():
    print(values)

#14.	Consultar la longitud del diccionario: len()
print("longitud")
print(len(jugadores))

#16.	Recorrer el diccionario con for e imprimir clave y valor: item()
print("Inprimir con items()")
for c  in jugadores.items():
    print(c)

"""
print("18.Monedas")
monedas = {'Euro':'€','Dolar': '$','Yen':'¥'}
moneda = input("Introduce la devisa: ")
if (moneda.title() in monedas):
    print(monedas[moneda.title()])
else:
    print("La divisa no esta.")

print("19.Dato de usuario")
persona={}
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad:"))
direccion = input("Ingrese su direccion: ")
telefono = int(input("Ingrese el numero: "))
persona={'nombre':nombre, 'edad' : edad, 'direccion':direccion, 'telefono':telefono}
print(f"{persona['nombre']} tiene {persona['edad']} vive en {persona['direccion']} con numero de {persona['telefono']}")