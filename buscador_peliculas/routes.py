from buscador_peliculas import app
from flask import render_template, request, redirect, flash
from buscador_peliculas.models import *

inicializar_bd()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/buscar')
def buscar():
    titulo = request.args.get('titulo', '')
    year = request.args.get('year', '')
    
    if not titulo:
        flash("Debes introducir un título para buscar")
        return redirect('/')
    
    peliculas = buscar_peliculas(titulo, year)
    
    return render_template('search.html', peliculas=peliculas, titulo=titulo, year=year)


@app.route('/pelicula/<imdb_id>')
def detalle_pelicula(imdb_id):
    pelicula = obtener_detalle_pelicula(imdb_id)
    
    if not pelicula:
        flash("No se pudo obtener la información de la película")
        return redirect('/')
    
    comentarios = obtener_comentarios(imdb_id)
    calificacion_data = obtener_promedio_calificacion(imdb_id)
    
    return render_template('details.html', 
                         pelicula=pelicula,
                         comentarios=comentarios,
                         calificacion_promedio=calificacion_data['promedio'],
                         calificacion_total=calificacion_data['total'])


@app.route('/pelicula/<imdb_id>/comentar', methods=['POST'])
def agregar_comentario(imdb_id):
    persona = request.form.get('persona', '')
    comentario = request.form.get('comentario', '')
    
    if not persona or not comentario:
        flash("Debes rellenar tu nombre y el comentario")
        return redirect(f'/pelicula/{imdb_id}')
    
    try:
        insertar_comentario(imdb_id, persona, comentario)
        flash("Comentario añadido correctamente!!!")
    except Exception as e:
        print(f"Error al guardar comentario: {e}")
        flash("Error al guardar el comentario")
    
    return redirect(f'/pelicula/{imdb_id}')


@app.route('/pelicula/<imdb_id>/calificar', methods=['POST'])
def agregar_calificacion(imdb_id):
    persona = request.form.get('persona', '')
    calificacion = request.form.get('calificacion', '')
    
    if not persona or not calificacion:
        flash("Debes rellenar tu nombre y la calificación")
        return redirect(f'/pelicula/{imdb_id}')
    
    try:
        calificacion = int(calificacion)
        if 1 <= calificacion <= 5:
            insertar_calificacion(imdb_id, persona, calificacion)
            flash("Calificación registrada correctamente!!!")
        else:
            flash("La calificación debe ser entre 1 y 5")
    except Exception as e:
        print(f"Error al guardar calificación: {e}")
        flash("Error al guardar la calificación")
    
    return redirect(f'/pelicula/{imdb_id}')
