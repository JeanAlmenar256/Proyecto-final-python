import psycopg2
from psycopg2 import extras
from utils.helpers import imprimir_error
from config import *

def conectar_db():
    try:
        return psycopg2.connect(
            host="localhost",
            database=BD_NAME,
            user="postgres",
            password="001aef2455ea",
            port="5432"
        )
    except psycopg2.Error as e:
        imprimir_error(f"Error de conexión: {e}")
        return None

def inicializar_db():
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = '''
            CREATE TABLE IF NOT EXISTS {TABLE_NAME}(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT)
            '''
            cursor.execute(sql)
            conn.commit()
    except psycopg2.Error as e:
        imprimir_error(f'Error al iniciar la base de datos {e}')

def registrar_producto(nombre, descripcion, categoria, cantidad, precio):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"INSERT INTO {TABLE_NAME} (nombre,descripcion,categoria,cantidad,precio) VALUES(?,?,?,?,?)", (nombre,descripcion,categoria,cantidad,precio))
            conn.commit()
            return True
        
    except psycopg2.Error as e:
        imprimir_error(f"Error al insertar nuevo producto.{e}")
        return False
    
def obtener_productos():
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME}")
            return cursor.fetchall()
    except psycopg2.Error as e:
        imprimir_error(f"Error al traer todos los productos. {e}")
        return []
    
def buscar_producto_id(id_prod):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE id = ?", (id_prod))
            return cursor.fetchone()
    except psycopg2.Error as e:
        imprimir_error(f"Error al buscar. {e}")
        return None
    
def buscar_producto_texto(termino):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            query = f"SELECT * FROM {TABLE_NAME} WHERE nombre LIKE ? OR categoria LIKE ?"
            cursor.execute(query, (f"%{termino}%",f'%{termino}%') )
            return cursor.fetchall()
    except psycopg2.Error as e:
        imprimir_error(f"Error al traer todos los prodctos. {e}")
        return []
    
def actualizar_producto(id_prod, nombre, descripcion, cantidad, precio, categoria):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            query = f"UPDATE {TABLE_NAME} SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=? WHERE id =?"
            cursor.execute(query, (nombre, descripcion, cantidad, precio, categoria, id_prod) )
            if cursor.rowcount > 0:
                conn.commit
                return True
            return False
    except psycopg2.Error as e:
        imprimir_error(f"Error al actualizar. {e}")
        return False

def eliminar_producto(id_prod):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute = (f"DELETE FROM {TABLE_NAME} WHERE id =?", (id_prod))
            if cursor.rowcount > 0:
                conn.commit
                return True
            return False
    except psycopg2.Error as e:
        imprimir_error(f"Error al ELIMINAR. {e}")
        return False
    
def reporte_bajo_stock(limite):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute = (f"SELECT * FROM {TABLE_NAME} WHERE cantidad <=?", (limite))
            return cursor.fetchall()
    except psycopg2.Error as e:
        imprimir_error(f"Error en el reporte. {e}")
        return []
