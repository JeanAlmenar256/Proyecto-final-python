from utils.helpers import *
from utils import db_manager 
import sys


def mostrar_tabla(productos):
    if not productos:
        print(f"No se encontraron productos.")
        return
    print(f"{'ID':<5} {'NOMBRE':<20} {'CATEGORIA':<15} {'PRECIO':<10} {'CANTIDAD':<10}")
    print('-' * 65)
    for prod in productos:
        print(f"{prod[0]:<5} {prod[1][:18]:<20} {prod[5][:13]:<15} ${prod[4]:<9.2f} {prod[3]:<10}")
    print('-' * 65)

def menu_registrar():
    imprimir_titulo("Registrar nuevo producto")
    nombre = validar_input_string("Ingresa el nombre del producto")
    descripcion = input("Ingresa la descripcion: ").strip()
    categoria = validar_input_string("Ingresa la categoria")
    cantidad = validar_input_int("Cantidad Inicial")
    precio = validar_input_float("Precio unitario")
    

    if db_manager.registrar_producto(nombre, descripcion, categoria, cantidad, precio):
        imprimir_exito('Producto registrado correctamente.')

def menu_mostrar():
    imprimir_titulo("Listado de Productos")
    productos = db_manager.obtener_productos()
    mostrar_tabla(productos)

def menu_actualizar():
    imprimir_titulo("Actualizar producto")
    menu_mostrar()

    id_prod = validar_input_int("Ingrese el ID del producto a modificar: ")
    producto_actual = db_manager.buscar_producto_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado.")

    print(f"Editando: {producto_actual[1]}")
    print(f"Deja vacio el campo que no quieres modificar")

    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripcion [{producto_actual}]: ").strip() or producto_actual[2]
    cant_str = input(f"Cantidad [{producto_actual[3]}]: ")
    nueva_cantidad = int(cant_str) if cant_str.isdigit() else producto_actual[3]
    precio_str = input(f"Precio [{producto_actual[4]}]: ").strip()
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]
    nuevo_categ = input(f"Nueva Cantidad [{producto_actual[5]}]: ").strip() or producto_actual[5]

    if db_manager.actualizar_producto(id_prod,nuevo_nombre,nuevo_desc,nueva_cantidad,nuevo_precio,nuevo_categ):
        imprimir_exito("Producto Actualizado")
    else: 
        imprimir_error("No se pudo actualizar el producto")

def menu_eliminar():
    imprimir_titulo("Eliminar Producto")
    menu_mostrar()

    id_prod = validar_input_int("ID del producto a eliminar")

    confirm = input(f"Esta seguro que desea eliminar este producto {id_prod}? s/n: ").lower()
    if confirm == "s":
        if db_manager.eliminar_producto(id_prod):
            imprimir_exito("Producto eliminado")
        else:
            imprimir_error("No se encontro ese ID")

def menu_buscar():
    imprimir_titulo("Busqueda de productos")
    print("1. Buscar por ID")
    print("2. Buscar por Nombre o Categoria")
    opcion = input("Ingresa la opcion: ")

    if opcion == "1":
        id_prod = validar_input_int("ID")
        respuesta = db_manager.buscar_producto_id(id_prod)
        if respuesta:
            mostrar_tabla([respuesta])
        else: 
            imprimir_error("No encontrado")
    elif opcion == "2":
        termino = validar_input_string("Termino de busqueda")
        respuesta = db_manager.buscar_producto_texto(termino)
        mostrar_tabla(respuesta)
    else:
        imprimir_error("Opcion invalida")

def menu_reporte():
    imprimir_titulo("Reporte de bajo stock")
    limite = validar_input_int("Ingrese el limite de la cantidad para el reporte")
    respuesta = db_manager.reporte_bajo_stock(limite)
    if respuesta:
        imprimir_exito(f"Se encontraron {len(respuesta)} productos con stock <= {limite}")
        mostrar_tabla(respuesta)
    else:
        imprimir_exito("Todos los productos superan ese limite de stock")

def main():
    # Asegurando que existe la base de datos
    db_manager.inicializar_db()

    while True:
        print("\n" + "="*30)
        print("   GESTION DE INVENTARIO")
        print("="*30)
        print("1. Registar producto")
        print("2. Mostrar todos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte bajo stock")
        print("7. SALIR")

        opcion = input("\n Selecciona una opcion: ")
        if opcion == "1":
            menu_registrar()
        elif opcion == "2":
            menu_mostrar()
        elif opcion == "3":
            menu_actualizar()
        elif opcion == "4":
            menu_eliminar()
        elif opcion == "5":
            menu_buscar()
        elif opcion == "6":
            menu_reporte()
        elif opcion == "7":
            print("Saliendo del sistema...")
            sys.exit()
        else: 
            imprimir_error("Opcion no valida, intente nuevamente!")




if __name__ == "__main__":
    main()
    

