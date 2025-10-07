def validate_range(num: int, 
             start: int, 
             end: int)-> int:
    '''
    Esta función valida un número dentro de un rango deseado.
    
    Parámetro 1: un número entero. |
    Parámetro 2: un número entero. |
    Parámetro 3: un número entero.

    Retorna un número entero.
    '''
    while num < start or num > end:
        num = int(input(f"Error. Ingrese nuevamente un número entre {start} y {end}: "))
    
    return num

def show_menu():
    '''
    La función printea el menú del programa.

    No recibe funciones.

    No retorna ningún valor.
    '''

    print('''Gestión de sucursales:
            1- Listar productos por tienda.
            2- Listar producto con el precio más alto y más bajo.
            3- Listar promedio del precio de los productos y
               ordenar las listas de menor a mayor.
            4- Salir.
            ''')

def show_elements_especific_column_in_list(lista1: list,
                                           lista2: list,
                                           colum: int):
    '''
    La función printea el producto y el precio de la tienda elegida.

    Parámetro 1: la lista de precios. |
    Parámetro 2: la lista de productos. |
    Parámetro 3: el índice.

    No retorna valores.
    '''
    for i in range(len(lista1)):
        print(f"Producto: {lista2[i]}")
        print(f"Precio: {lista1[i][colum]}")
        print("-" * 20)

def search_smallest_or_biggest_number_list(lista: list,
                                           search: str)-> list:
    '''
    La función busca el valor más pequeño ('s') o más grande 
    ('b') en una matriz (lista de listas).

    Parámetro 1: una matriz. | 
    Parámetro 2: el criterio de búsqueda.

    Retorna el valor y su posición [valor, fila, columna].
    '''
    valor = lista[0][0]
    for i in range(len(lista)):
        for j in range(len(lista[i])):
            if (search == "s") and (lista[i][j] < valor):
                valor = lista[i][j]
                fila = i
                columna = j
            if (search == "b") and (lista[i][j] > valor):
                valor = lista[i][j]
                fila = i
                columna = j
    
    return [valor, fila, columna]

def show_result(lista_precio: list,
                lista_producto: list,
                b_or_s: str):
    '''
    La función printea la tienda, el producto y el precio de
    la matriz resultado.

    Parámetro 1: una lista. | 
    Parámetro 2: una lista. | 
    Parámetro 3: si se está mostrando el valor más bajo o el más
    alto.

    No retorna valores.
    '''
    print(f"El producto con el precio más {b_or_s} está en la " \
          f"Tienda {lista_precio[2] + 1} y es:")
    print(f"Producto: {lista_producto[lista_precio[1]]}")
    print(f"Precio: {lista_precio[0]}")
    print("-" * 20)

def do_average_products(lista_1: list)-> list:
    '''
    La función realiza el promedio de la suma de los enteros
    dentros de listas dentro de una matriz.

    Parámetro 1: la lista de enteros.

    Retorna una lista con los promedios.
    '''
    lista_promedios = [0] * len(lista_1)
    
    for i in range(len(lista_1)):
        promedio = 0
        
        for j in range(len(lista_1[i])):
            promedio += lista_1[i][j]

        resultado = promedio / len(lista_1[i])
        lista_promedios[i] = resultado

    return lista_promedios

def sort_lists(lista_principal: list,
               lista_secundaria: list,
               lista_terciaria: list):
    '''
    La función realiza el ordenamiento de múltiples listas paralelas.

    Parámetro 1: la lista principal que se toma para el criterio 
    de ordenamiento. | 
    Parámetro 2: la lista secundaria. |
    Parámetro 3: la última lista.

    No retorna valores.
    '''
    for i in range(len(lista_principal)):
        for j in range(i + 1, len(lista_principal)):
            if lista_principal[i] > lista_principal[j]:
            
                aux_principal = lista_principal[i]
                lista_principal[i] = lista_principal[j]
                lista_principal[j] = aux_principal

                aux_secundario = lista_secundaria[i]
                lista_secundaria[i] = lista_secundaria[j]
                lista_secundaria[j] = aux_secundario

                aux_terciario = lista_terciaria[i]
                lista_terciaria[i] = lista_terciaria[j]
                lista_terciaria[j] = aux_terciario
