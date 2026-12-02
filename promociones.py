# Fase 5 - Problema 2: promociones del restaurante
CATEGORIA_OBJETIVO = 'Platos fuertes'
UMBRAL = 30000
DESCUENTO = 15


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base * (100 - DESCUENTO) / 100
    return precio_base


def main():
    menu = [
        ['Pechuga a la plancha', 'Platos fuertes', 36000],
        ['Pasta vegetariana', 'Platos fuertes', 30000],
        ['Filete de res', 'Platos fuertes', 48000],
        ['Arroz con pollo', 'Platos fuertes', 28000],
        ['Tabla de entradas', 'Entradas', 34000],
        ['Limonada natural', 'Bebidas', 8000]
    ]
    print('PROMOCIONES DEL RESTAURANTE (COP)')
    print(f'{"Producto":25} {"Base":>12} {"Final":>12}')
    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f'{nombre:25} {precio_base:12,.0f} {precio_final:12,.0f}')


if __name__ == '__main__':
    main()
