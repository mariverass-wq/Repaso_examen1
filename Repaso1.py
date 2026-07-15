# producto = {codigo: [tipo, nombre, sabor, tamaño, vegano], ...}
productos = {
    'TRTO1':['Torta', 'Selva Negra', 'Chocolate', 'Grande', 'No'],
    'TRT02':['Torta', 'Tres Leches', 'Vainilla', 'Mediana', 'No'],
    'GAL01':['Galleta', 'Chips de Choco', 'Chocolate', 'Individual', 'No'],
    'GAL02':['Galleta', 'Avena y Pasas', 'Avena', 'Individual', 'Si'],
    'PAN01':['Pan', 'Baguette', 'Natural', 'Grande', 'Si'],
    'PAN02':['Pan', 'Croissant', 'Mantequilla', 'Individual', 'No'],
    'BEB01':['Bebida', 'Cafe Latte', 'Cafe', 'Mediano', 'No'],
    'BEB02':['Bebida', 'Jugo Natural', 'Naranja', 'Grande', 'Si'],
}

# inventario ={codigo[precio, cantidad]}
inventario = {
    'TRT01':[18990, 3],
    'TRT02':[15990, 2],
    'GAL01':[1290, 40],
    'GAL02':[1390, 25],
    'PAN01':[1990, 15],
    'PAN02':[1490, 30],
    'BEB01':[3490, 12],
    'BEB02':[2990, 8],
    'TRT09':[21990, 0],
}

def menu(): #Se define la función menú, sin parametros ni return
    print('''
        *** MENÚ PRINCIPAL ***
        1. Stock por tipo
        2. Busqueda por precio
        3. Agregar producto
        4. Actualizar precio
        5. Eliminar producto
        6. Salir
        ''')
    
def elegir_opcion():
    while True:
        try:
            opc = int(input('Ingrese una opción:'))
            if opc >= 1 and opc <= 6:
                return opc
            else:
                print('Debe ingresar un valor entre 1 y 6:')
        except ValueError:
            print('Error. Debe ingresar un caracter númerico') 


def stock_tipo(tipo, productos, inventario):#tipo(es lo que el usuario ingresa) y los dos diccionarios productos e inventario, tal como dice la info de no usarlos como variables globales
    stock = 0 #en esta variable acumuladora se iran sumando la cantidad total de las unidades que se buscan
    for clave, valor in productos.items(): #Se debe colocar .items ya que de esta manera nos devolvera la cave y el valor, si no se pone .itemsa daria error.
        #Con .strip() se quitan los espacios al principio y final, con .lower() se transforma a minuscula.
        if valor[0].strip().lower() == tipo.strip().lower():
            stock = stock + inventario[clave][1]
    
    print(f'El stock del tipo {tipo} es: {stock}')




#ESTA SERA LA FUNCIÓN PRINCIPAL (se deben llamar a todas las funciones dentro de esta)
def ejecutar_sofware(): #Se define otra funcion para llamar a la funcion de menu y que pueda aparece el menu en la terminal
   while True: #Se coloca un while True para que pregunte continuamente las opciones
        menu() #Aqui se esta llamando la funcion menu para que pueda aparecer
        opc = elegir_opcion () #se le debe asignar una variable a la funcion en donde se guardara la opcion elegida

        if opc == 1:
            ejecutar_sofware() #Aqui se llama a la funcion ejecutar_sofware() para que pueda aparecer lo que hay dentro