import sqlite3
from colorama import Fore,Style,init
init(autoreset=True)
conexion=sqlite3.connect('E:/Desktop/ENTREGA FINAL/entrega final.db')                                                                                                    #Transcripción (CLASE 13)
cursor=conexion.cursor()                                                                                                                                                 #NOT NULL. No se puede saltear, es obligatorio. AUTOINCREMENT. Se incrementa automáticamente el valor de la columna id cada vez que se agrega un nuevo registro a la tabla. PRIMARY KEY. La columna id es la clave primaria de la tabla, lo que significa que cada valor en esta columna debe ser único y no nulo.
cursor.execute('''CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, precio REAL NOT NULL, categoria TEXT NOT NULL)''')   #Traduce los comandos a un formato que la computadora pueda entender, en este caso, crea una tabla llamada productos con 4 columnas: id, nombre, precio y categoría del libro. Si la tabla ya existe, no hace nada.
conexion.commit()
def volver():
    print(Fore.YELLOW+'ingrese 0 para volver atrás')
def error():                                                                                                                                                             #Comandos mayormente son con MAYÚSCULAS, y los nombres de las columnas son con minúsculas.
    print(Fore.RED+'_____________Numeros enteros mayores a 0, por favor______________')         #comentarios para cuando releea el código xd                                                         #Cada vez que deba hacer cambios en la base de datos, debo ejecutar el comando commit() para guardar los cambios. Sino, los cambios no se guardarán en la base de datos.
#Luego close() para cerrar la conexión a la base de datos. Esto es importante para liberar recursos y asegurarse de que los cambios se guarden correctamente.

def mostrar_productos():
    cursor .execute('SELECT id, nombre, precio, categoria FROM productos')
    productos = cursor.fetchall()
    if not productos:
        print(Fore.YELLOW+'Upss, parece que no hay productos en la lista.')
    for id, nombre, precio, categoria in productos:
        print(f'id:{id}|{Fore.LIGHTCYAN_EX}{nombre}{Fore.RESET}|{Fore.GREEN} ${precio} {Fore.RESET}|{Fore.LIGHTMAGENTA_EX}{categoria}')
while True: 
    print ('+__________________________ __ __ ____________________________+')
    print (f'Bienvenido a la tienda virtual de libros,{Fore.LIGHTCYAN_EX+ Style.BRIGHT}soul!')
    print ('Por favor, seleccione entre las opciones:')
    print ('_._._._._._._._._._._._')
    inicio=print (f'{1}. Agregar producto. \n{2}. Mostrar productos. \n{3}. Buscar productos. \n{4}. Eliminar producto. \n{5}. Actualizar producto. \n{6}. salir.')
    print ('_._._._._._._._._._._._')
    print ('+__________________________ __ __ ____________________________+')               
    try:
        opciones= int (input ('seleccione un número: ')) 
    except ValueError:
        print ('Por favor, ingrese un número de la lista.')
        continue
    match opciones:
        case 1:
            while True:
                    item=str(input(f'escriba el nombre del item, o {0} si quiere volver al inicio: ')).lower().strip()
                    if item=='0':
                        break
                    if item.isdigit() or item =="":
                        print(Fore.RED+'Escriba el nombre del item, por favor')
                        continue
                    try:
                        precio= int (input ('Precio del item: '))
                        if precio == 0:
                            print(Fore.RED+f'El precio de {Fore.YELLOW}{item}{Fore.RESET} no puede ser 0')
                            break
                        
                        if precio<0:
                            error()
                            continue
                    except ValueError:
                        print(Fore.RED+'El precio ingresado no es válido, por favor ingrese un número válido.')
                        continue
                    categoria= str(input('Ingrese la categoría del item, Si tiene dos categorías o más, separar con /: ')).lower().strip()
                    if categoria.isdigit() or categoria == "": #<-- isdigit() sirve aquí porque no acepta alphanumerics, es decir "hola111" ni espacios vacíos. isdigit() solo funciona dando True si es full numeros "1111"
                        print(Fore.RED+'Ingrese la categoría del item, por favor')
                        continue #.strip-Elimina espacios en blanco (CLASE4) .split()-corta el texto ingresado por el usuario en ('/')
                    lista_categorías=[c.strip() for c in categoria.split(' / ') if c.split()]  #Separa las categorías en una lista si hay más de una, en caso de.
                    categoria= '/'.join(lista_categorías)  #Une categorías en una cadena separada por /.
                    try:
                        cursor.execute('BEGIN TRANSACTION')  #Cambios realizados en la base de datos se guardan de manera temporal hasta que se confirme la transacción con COMMIT 
                        cursor.execute('INSERT INTO productos (nombre, precio, categoria) VALUES (?, ?, ?)', (item, precio, categoria)) #'(?, ?, ?)' Toman el lugar de los valores que se van a insertar en la tabla, es decir (item, precio, categoría)
                        conexion.commit()
                        print (f'Su item {Fore.LIGHTCYAN_EX} {item} {Fore.RESET} se guardó con éxito') #Lo hace más seguro, ya que evita inyecciones SQL y otros problemas de seguridad. (Evita inyecciones de string por usuarios maliciosos)
                    except sqlite3.Error as e: #--->Evita fallos inesperados.
                        conexion.rollback() #<---Por si falla para evitar que guarde cambios. NO OLVIDAR DE NUEVO.
                        print(Fore.RED+Style.BRIGHT+f'Error al guardar {e}')
                    print ('Sus items actuales son:')
                    mostrar_productos()
        case 2:
            print ('Ver todos los items!')
            cursor.execute('SELECT id, nombre, precio, categoria FROM productos')
            productos= cursor.fetchall()
            if productos:
                print ('Su lista de productos es: ')
                mostrar_productos()                                                                                                                                                                                       
                suma_total_lista=sum(precio for _, _, precio, _ in productos)
                print (f'el valor de su lista es: ${suma_total_lista}')
            if not productos:
                print (Fore.LIGHTYELLOW_EX+'No hay items en la lista...')
        case 3:
            while True: #---> Tiene sentido que tenga más opciones. 
                volver()
                print (Fore.GREEN+'Buscar producto')
                print('Selecione como desea buscar producto.')
                print(f'{1}. Por nombre. \n{2}. Por precio. \n{3}. Por categoría.')
                try:
                    opciones_ingresar=int(input('Ingrese su elección: '))
                except ValueError: #---------------
                    print(Fore.RED+'Ingrese un número de entre las opciones, por favor: ')
                    continue
                if opciones_ingresar==0:
                    break
                match opciones_ingresar:
                        case 1:
                            volver()
                            busqueda=str(input('Ingrese el nombre del producto que desea buscar: ')).lower().strip()
                            if busqueda=='0':
                                break
                            if not busqueda:
                                print(Fore.RED+'Debe escribir un nombre para buscarlo.')
                                continue
                            encontrados = cursor.execute('SELECT id, nombre, precio, categoria FROM productos WHERE nombre LIKE ?', ('%' + busqueda + '%',)).fetchall() #Permite consultar en base de datos mediante dos opciones: Listar datos registrados o buscar uno en particular. 1) SELECT * FROM *, o 2) SELECT * FROM * WHERE nombre = ? --> Para buscar uno en específico, en vez de recuperar todo el registro en la terminal.
                            if encontrados: #Fetchall() Mostrará todas las coincidencias de nombres, tal vez uno tenga otro precio con envío o busqueda en local,¿? Futura actualización ah
                                for id, nombre, precio, categoria in encontrados:
                                    print(f'id:{id}|{Fore.LIGHTCYAN_EX}{nombre}{Fore.RESET}|{Fore.GREEN} ${precio} {Fore.RESET}|{Fore.LIGHTMAGENTA_EX}{categoria}')
                            else:
                                print(Fore.LIGHTYELLOW_EX+f'No se encontraron productos para "{busqueda}"')
                        case 2:
                            
                            print('Por precio.')
                            print (Fore.RED+'Ingrese cualquier letra para regresar')
                            try:
                                ingresar_precioMIN=int(input('Ingrese el monto inicial del rango que está buscando: '))
                                ingresar_precioMAX=int (input('Ingrese el monto final del rango que está buscando: ')) #--si funca con ambos,check
                            except ValueError:
                                print(Fore.RED+'Por favor, ingrese valores numéricos')
                                continue
                            if ingresar_precioMIN < 0 or ingresar_precioMAX < 0:
                                print(Fore.RED+'Los precios no pueden ser negativos...')
                                continue
                            if ingresar_precioMIN> ingresar_precioMAX: #--->Por si usuario ingresa al revés los datos se vuelven a voltear.
                                ingresar_precioMIN,ingresar_precioMAX=ingresar_precioMAX,ingresar_precioMIN
                                print(F'A continuación se encuentra la lista de productos entre el rango de:{Fore.GREEN}{ingresar_precioMIN}{Fore.RESET} a {Fore.GREEN}{ingresar_precioMAX}')
                            encontrar_precio=cursor.execute('SELECT id, nombre, precio, categoria FROM productos WHERE precio BETWEEN ? AND ? ORDER BY precio ASC',( ingresar_precioMIN, ingresar_precioMAX )).fetchall()
                            if encontrar_precio:
                                print(f'La búsqueda entre {Fore.GREEN}{ingresar_precioMIN}{Fore.RESET} y {Fore.GREEN}{ingresar_precioMAX}{Fore.RESET}, da: ') 
                                for id, nombre, precio, categoria in encontrar_precio:
                                    print(f'id:{id}|{Fore.LIGHTCYAN_EX}{nombre}{Fore.RESET}|{Fore.GREEN} ${precio} {Fore.RESET}|{Fore.LIGHTMAGENTA_EX}{categoria}')
                            else:
                                print (Fore.RED+f'No se han encontrado valores entre {Fore.GREEN}{ingresar_precioMIN}{Fore.RESET} y {Fore.GREEN}{ingresar_precioMAX}')
                        case 3:
                            print('Ingrese 0 para volver al inicio')
                            print(Fore.LIGHTBLUE_EX+'Por categoría')
                            ingresar_categoría=input('Ingrese la categoría:').lower().strip()
                            if ingresar_categoría=='0':
                                continue
                            if not ingresar_categoría:
                                print(Fore.RED+'No puede dejar la categoría vacía.')
                                continue
                            encontrados_categoria = cursor.execute('SELECT id, nombre, precio, categoria FROM productos WHERE categoria LIKE ?', ('%' + ingresar_categoría + '%',)).fetchall() 
                            if encontrados_categoria:
                                for id, nombre, precio, categoria in encontrados_categoria:
                                    print(f'id:{id}|{Fore.LIGHTCYAN_EX}{nombre}{Fore.RESET}|{Fore.GREEN} ${precio} {Fore.RESET}|{Fore.LIGHTMAGENTA_EX}{categoria}')#---Colorama, (CLASE15)
                            else:
                                print(Fore.YELLOW+'No se han encontrado productos con esa categoría.')
                                continue
                                
        case 4:
            while True:
                print (Fore.RED+'Eliminar producto')
                print ('Su lista actual se compone de: ')
                mostrar_productos()
                try:
                    caso_4 = int(input('Escriba el id del item que desea eliminar, o escriba 0 si desea volver al inicio: '))
                    if caso_4 == 0:
                        break
                except ValueError:
                        print (Fore.RED + 'Por favor, ingrese un número válido.')
                        continue
                try:    #BEGIN TRANSACTION-> Cambios realizados en la base de datos después de esta línea quedarán pendientes de guardarse hasta que se confirme el commit().
                    conexion.execute('BEGIN TRANSACTION') ##Recordar, va luego de la validación de la entrada del usuario, para que no se ejecute si el usuario ingresa un valor inválido.
                    cursor.execute('DELETE FROM productos WHERE id = ?', (caso_4,)) # Se inicia estableciendo conexión con la base de datos.
                
                    if cursor.rowcount == 0:
                        print (Fore.RED+'No existe un producto con ese id. Intente nuevamente con un id válido.')
                        conexion.rollback()  #Si no se encuentra el producto,deshace el DELETE, no se realizan cambios en la base de datos.
                        continue 
                    seguro1=(Fore.RED+f'¿Está seguro que desea eliminar el producto con id:{caso_4}? (S) para CONTINUAR, ')
                    seguro=input (seguro1+Fore.LIGHTYELLOW_EX+'OTRA tecla para CANCELAR: ').lower().strip()
                    if seguro != 's':
                        print(Fore.GREEN+'Operación cancelada.')
                        conexion.rollback()  #Deshace DELETE.
                        continue
                    conexion.commit()
                    print(Fore.GREEN+Style.BRIGHT+f'El item con id:{caso_4} ha sido eliminado con éxito. ')
                except sqlite3.Error as e:  #Se manejan posibles errores que pueden surgir durante la ejecución.
                    conexion.rollback()     #Si ocurre un error,se imprime el print con mensaje de error específico (CLASE 15)
                    print (Fore.RED+Style.BRIGHT+f'Ha ocurrido un error. No se pudo elliminar {e}')
                
        case 5:
            print ('Actualizar producto')
            while True:
                try:
                    print ('Su lista actual se compone de: ')
                    mostrar_productos()
                    id_actualizar= int(input(f'Ingrese el {Fore.LIGHTCYAN_EX}id {Fore.RESET}del producto a actualizar,o{Fore.YELLOW} 0 {Fore.RESET}para volver: '))
                    if id_actualizar==0:
                        break
                    if id_actualizar=="":
                        print(Fore.RED+'Ingrese un id valido, o 0 para salir, por favor')
                        continue
                    cursor.execute ('SELECT nombre, precio, categoria FROM productos WHERE id = ?', (id_actualizar,))
                except ValueError:
                    print (Fore.RED+'Por favor ingrese un código válido:')
                    continue
                producto = cursor.fetchone()
                if producto is None:
                    print(Fore.RED+'No se encontró producto con ese id. Intente nuevamente.')
                    continue
                nombre_actual, precio_actual, categoria_actual = producto
                volver()
                nuevo_nombre=input(f'Ingrese el nuevo nombre, o {Fore.YELLOW} ENTER {Fore.RESET}para dejar el valor igual:').lower().strip()
                if nuevo_nombre=='0':
                    break
                if not nuevo_nombre:
                    nuevo_nombre=nombre_actual
                nuevo_precio=(input(f'Ingrese el nuevo precio, o {Fore.YELLOW} ENTER {Fore.RESET} para dejar el valor igual:'))
                if nuevo_precio=='0':
                    break
                if not nuevo_precio:
                    nuevo_precio=precio_actual
                else:
                    try:
                        nuevo_precio=float(nuevo_precio)
                        if nuevo_precio<0:
                            error()
                            continue
                    except ValueError:
                        print(Fore.RED+'Por favor ingrese un valor válido.')
                        continue
                nueva_categoria=input(f'Ingrese la nueva categoría,o {Fore.YELLOW} ENTER {Fore.RESET} para dejar el valor igual:').lower().strip()
                if nueva_categoria=='0':
                    break
                if not nueva_categoria:
                    nueva_categoria=categoria_actual
                try:
                    conexion.execute('BEGIN TRANSACTION')    
                    cursor.execute('UPDATE productos SET nombre = ?, precio = ?, categoria = ? WHERE id = ?', (nuevo_nombre, nuevo_precio, nueva_categoria, id_actualizar)) #Enlaza
                    conexion.commit()
                    print(Fore.GREEN+Style.BRIGHT+f'Producto con id:{id_actualizar} actualizado correctamente.')
                except sqlite3.Error as e:
                    conexion.rollback()
                    print(Fore.RED+f'Error al actualizar el producto: {e}')
        case 6:
                print (Fore.CYAN+Style.BRIGHT+'Salir del programa!')
                conexion.close()
                break
        case _:
            print(Fore.RED+'Por favor, un número válido, del 1 al 6.')
            
