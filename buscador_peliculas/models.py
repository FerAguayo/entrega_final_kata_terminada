from buscador_peliculas.conexion import Conexion
from datetime import datetime
import requests
from buscador_peliculas import app

def buscar_peliculas(titulo, year=''):
    params = {
        'apikey': app.config['API_KEY'],
        's': titulo,
        'type': 'movie'
    }
    if year:
        params['y'] = year
    
    try:
        response = requests.get(app.config['WEB_API'], params=params)
        data = response.json()
        
        if data.get('Response') == 'True':
            return data.get('Search', [])
        else:
            return []
    except Exception as e:
        print(f"Error: {e}")
        return []


def obtener_detalle_pelicula(imdb_id):
    params = {
        'apikey': app.config['API_KEY'],
        'i': imdb_id,
        'plot': 'full'
    }
    
    try:
        response = requests.get(app.config['WEB_API'], params=params)
        data = response.json()
        
        if data.get('Response') == 'True':
            return data
        else:
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def crear_tabla_comentarios():
    query = """
    CREATE TABLE IF NOT EXISTS comentarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_pelicula TEXT NOT NULL,
        persona TEXT NOT NULL,
        comentario TEXT NOT NULL,
        fecha DATE NOT NULL
    )
    """
    conn = Conexion(query)
    conn.con.commit()
    conn.con.close()


def insertar_comentario(id_pelicula, persona, comentario):
    fecha_actual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    query = "INSERT INTO comentarios (id_pelicula, persona, comentario, fecha) VALUES (?, ?, ?, ?)"
    conn = Conexion(query, [id_pelicula, persona, comentario, fecha_actual])
    conn.con.commit()
    conn.con.close()


def obtener_comentarios(id_pelicula):
    query = "SELECT * FROM comentarios WHERE id_pelicula = ? ORDER BY fecha DESC"
    conn = Conexion(query, [id_pelicula])
    
    filas = conn.res.fetchall()
    columnas = conn.res.description
    
    lista_comentarios = []
    for f in filas:
        posicion = 0
        diccionario = {}
        for c in columnas:
            diccionario[c[0]] = f[posicion]
            posicion += 1
        lista_comentarios.append(diccionario)
    
    conn.con.close()
    return lista_comentarios


def crear_tabla_calificaciones():
    query = """
    CREATE TABLE IF NOT EXISTS calificaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_pelicula TEXT NOT NULL,
        persona TEXT NOT NULL,
        calificacion INTEGER NOT NULL CHECK(calificacion >= 1 AND calificacion <= 5),
        fecha DATE NOT NULL
    )
    """
    conn = Conexion(query)
    conn.con.commit()
    conn.con.close()


def insertar_calificacion(id_pelicula, persona, calificacion):
    fecha_actual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    query = "INSERT INTO calificaciones (id_pelicula, persona, calificacion, fecha) VALUES (?, ?, ?, ?)"
    conn = Conexion(query, [id_pelicula, persona, calificacion, fecha_actual])
    conn.con.commit()
    conn.con.close()


def obtener_promedio_calificacion(id_pelicula):
    query = "SELECT AVG(calificacion) as promedio, COUNT(*) as total FROM calificaciones WHERE id_pelicula = ?"
    conn = Conexion(query, [id_pelicula])
    
    resultado = conn.res.fetchone()
    conn.con.close()
    
    if resultado and resultado[1] > 0:
        return {
            'promedio': round(resultado[0], 1),
            'total': resultado[1]
        }
    else:
        return {'promedio': 0, 'total': 0}


def inicializar_bd():
    crear_tabla_comentarios()
    crear_tabla_calificaciones()
