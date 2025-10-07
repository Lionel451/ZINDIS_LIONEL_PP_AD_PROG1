from funciones_parcial import *

# lista de productos
productos = ["Arroz", "Fideos", "Aceite", "Azucar"]

# matriz de productos por tienda (cada fila corresponde a un producto,
# y cada columna corresponde una tienda)
precios = [
    [120, 115, 130], # Arroz
    [80, 85, 78],    # Fideos
    [200, 210, 190], # Aceite
    [95, 100, 90]    # Azucar
]

# Variable de control
seguir = True

while seguir:
    show_menu()

    opcion = int(input("Ingrese una de las opciones disponibles: ")) # Pedido de la opción
    opcion = validate_range(opcion, 1, 4) # Validación

    if opcion == 1:
        tienda = int(input("Ingrese el número de tienda para ver sus productos(1|2|3): ")) #Pedido de la tienda para listar sus productos
        tienda = validate_range(tienda, 1, 3) # Validación
        
        print(f"¡¡ Ha seleccionado la tienda {tienda} !!")
        tienda -= 1 # Resto 1 para luego usar la variable como índice
        show_elements_especific_column_in_list(precios, productos, tienda) # Listo los productos de la tienda indicada

    elif opcion == 2:
        precio_mas_bajo = search_smallest_or_biggest_number_list(precios, "s") # Busco el precio más bajo
        precio_mas_alto = search_smallest_or_biggest_number_list(precios, "b") # y acá el más alto
        
        show_result(precio_mas_bajo, productos, "bajo") # Muestro el resultado del precio bajo
        show_result(precio_mas_alto, productos, "alto") # y acá del precio alto

    elif opcion == 3:
        lista_promedios = do_average_products(precios) # Saco los promedios de los precios de los productos
        
        # Ordeno dichos promedios del menor al mayor junto con las otras listas para mantener la sincronización
        sort_lists(lista_promedios, productos, precios)
        
        # Printeo los promedios
        for i in range(len(lista_promedios)):
            print(f"El promedio de los precios de {productos[i]} "\
                  f"es {lista_promedios[i]}")
            print("-" * 20)

    else:
        # Confirmación en caso de que se presione 4
        confirmacion = input("¿Está seguro de que desea salir? S/N: ")

        while confirmacion != "S" and confirmacion != "N":
            confirmacion = input("Error. Escriba 'S' para "\
                                 "salir o 'N' para volver al menú principal: ")
        
        if confirmacion == "S":
            seguir = False