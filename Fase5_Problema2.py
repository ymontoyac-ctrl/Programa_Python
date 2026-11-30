# Nombre del estudiante: Yuliana Montoya Chitiva
# Grupo: 910
# Programa: Ingenieria de sistemas
# Codigo Fuente: autoria propia

menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza", "Comidas rapidas", 35000],
    ["Pasta", "Platos fuertes", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Jugo natural", "Bebidas", 12000]
]

categoria_objetivo = "Comidas rapidas"
umbral = 20000

def calcular_precio(precio_base, categoria):

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base

    return precio_final

print("----- MENU DEL RESTAURANTE -----")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio(precio_base, categoria)

    print("--------------------------------")
    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)