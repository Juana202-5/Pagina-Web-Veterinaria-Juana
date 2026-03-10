from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "secret_key_vete"

# Configuración de MongoDB (Asegúrate de usar tu URI de Atlas o Local)
client = MongoClient("tu_uri_de_mongodb_aqui")
db = client['VeterinariaDB']

# --- RUTAS ---

@app.route('/')
def index():
    return render_template('index.html')

# --- MÓDULO DE MASCOTAS (PACIENTES) ---

@app.route('/mascotas')
def listar_mascotas():
    # Obtenemos todas las mascotas de la colección
    mascotas = db.mascotas.find()
    return render_template('mascotas.html', mascotas=mascotas)

@app.route('/registrar_mascota', methods=['POST'])
def registrar_mascota():
    if request.method == 'POST':
        # Datos de la mascota
        datos_mascota = {
            "nombre": request.form['nombre_mascota'],
            "especie": request.form['especie'], # Perro, Gato, etc.
            "raza": request.form['raza'],
            "edad": request.form['edad'],
            "peso": request.form['peso'],
            "nombre_dueno": request.form['nombre_dueno'],
            "contacto_dueno": request.form['telefono']
        }
        
        # Insertar en la colección 'mascotas'
        db.mascotas.insert_one(datos_mascota)
        flash("Mascota registrada con éxito")
        return redirect(url_for('listar_mascotas'))

# --- MÓDULO DE CONSULTAS (HISTORIAL CLÍNICO) ---

@app.route('/consulta/<id_mascota>', methods=['GET', 'POST'])
def nueva_consulta(id_mascota):
    if request.method == 'POST':
        consulta = {
            "id_mascota": ObjectId(id_mascota),
            "fecha": request.form['fecha'],
            "motivo": request.form['motivo'],
            "diagnostico": request.form['diagnostico'],
            "tratamiento": request.form['tratamiento']
        }
        db.historial.insert_one(consulta)
        flash("Consulta guardada")
        return redirect(url_for('listar_mascotas'))
    
    mascota = db.mascotas.find_one({"_id": ObjectId(id_mascota)})
    return render_template('nueva_consulta.html', mascota=mascota)

if __name__ == '__main__':
    app.run(debug=True)