from flask import Flask, render_template, request, redirect, url_for, session
import csv

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta'  # Necesario para usar sesiones

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def aboutPage():
    return "About Page"


# Ruta para el manejo de register.html
@app.route("/register", methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        nombres = request.form['Nombres']
        contraseña = request.form['Contraseña']
        
        # Guardar en data.csv
        with open('data.csv', mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([nombres, contraseña])
        
        # Guarda el mensaje en sesión temporalmente
        session['mensaje_registro'] = "✅ Registro exitoso"
        return redirect("/login")
    
    return render_template("register.html")

# Ruta para el manejo de login.html
@app.route("/login", methods=['GET', 'POST'])
def login():

    # Inicializar variables para el mensaje y el popup
    mensaje = ""
    show_popup = False

    # Mostrar mensaje de registro si existe
    if 'mensaje_registro' in session:
        mensaje = session.pop('mensaje_registro')
        show_popup = True

    if request.method == 'POST':
        nombre = request.form['Nombres']
        contraseña = request.form['Contraseña']

        # Leer data.csv para verificar usuario y contraseña
        with open('data.csv', mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)

            # Verifica si el usuario y contraseña coinciden
            # Se espera que el CSV tenga al menos dos columnas: nombre y contraseña
            for row in reader:
                if len(row) >= 2 and row[0] == nombre and row[1] == contraseña:
                    session['usuario'] = nombre
                    session['is_admin'] = (nombre == 'admin')

                    # Redirige a admin si es admin, si no al menú normal
                    if nombre == 'admin':
                        return redirect(url_for('admin_panel'))
                    else:
                        return redirect(url_for('menu'))
                    
        mensaje = "❌ Usuario o contraseña incorrectos"
        show_popup = True

    return render_template("login.html", mensaje=mensaje, show_popup=show_popup)

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/cancha1", methods=['GET', 'POST'])
def cancha1():

    dia_seleccionado = request.form.get('dia', 'Lunes')  # Por defecto 'Lunes'
    horarios = horarios_canchas[dia_seleccionado]
    mensaje = ''

    # Verifica si se ha enviado un horario para reservar
    if request.method == 'POST' and 'horario' in request.form:
        # Obtiene el usuario de la sesión
        usuario = session.get('usuario')
        horario = request.form['horario']
        cancha = "Cancha 1"

        # Guardar en reservas.csv
        with open('reservas.csv', mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([usuario, cancha, dia_seleccionado, horario])
        mensaje = "✅ Reserva realizada"

    return render_template("cancha1.html",
                           horarios=horarios,
                           dia_seleccionado=dia_seleccionado,
                           dias=list(horarios_canchas.keys()),
                           usuario=session.get('usuario'),
                           mensaje=mensaje)

@app.route("/cancha2", methods=['GET', 'POST'])
def cancha2():

    dia_seleccionado = request.form.get('dia', 'Lunes')  # Por defecto 'Lunes'
    horarios = horarios_canchas[dia_seleccionado]
    mensaje = ''
    if request.method == 'POST' and 'horario' in request.form:
        usuario = session.get('usuario', 'Invitado')
        horario = request.form['horario']
        cancha = "Cancha 2"

        # Guardar en reservas.csv
        with open('reservas.csv', mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([usuario, cancha, dia_seleccionado, horario])
        mensaje = "✅ Reserva realizada"
        
    return render_template("cancha2.html",
                           horarios=horarios,
                           dia_seleccionado=dia_seleccionado,
                           dias=list(horarios_canchas.keys()),
                           usuario=session.get('usuario'),
                           mensaje=mensaje)

@app.route("/cancha3", methods=['GET', 'POST'])
def cancha3():

    dia_seleccionado = request.form.get('dia', 'Lunes')  # Por defecto 'Lunes'
    horarios = horarios_canchas[dia_seleccionado]
    mensaje = ''
    if request.method == 'POST' and 'horario' in request.form:
        usuario = session.get('usuario', 'Invitado')
        horario = request.form['horario']
        cancha = "Cancha 3"

        # Guardar en reservas.csv
        with open('reservas.csv', mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([usuario, cancha, dia_seleccionado, horario])
        mensaje = "✅ Reserva realizada"
        
    return render_template("cancha3.html",
                           horarios=horarios,
                           dia_seleccionado=dia_seleccionado,
                           dias=list(horarios_canchas.keys()),
                           usuario=session.get('usuario'),
                           mensaje=mensaje)


HORARIOS_DIARIOS = [
    "6:00", "7:00", "8:00", "9:00", "10:00", "11:00", "12:00",
    "13:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00",
    "20:00", "21:00", "22:00", "23:00"
]

horarios_canchas = {
    "Lunes": HORARIOS_DIARIOS.copy(),
    "Martes": HORARIOS_DIARIOS.copy(),
    "Miércoles": HORARIOS_DIARIOS.copy(),
    "Jueves": HORARIOS_DIARIOS.copy(),
    "Viernes": HORARIOS_DIARIOS.copy(),
    "Sábado": HORARIOS_DIARIOS.copy(),
    "Domingo": HORARIOS_DIARIOS.copy()
}


@app.context_processor
def inject_usuario():
    return dict(usuario=session.get('usuario'))

@app.route("/admin", methods=['GET', 'POST'])
def admin_panel():
    if not session.get('is_admin'):
        return redirect(url_for('login'))

    reservas = []
    with open('reservas.csv', mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        for idx, row in enumerate(reader):
            reservas.append({'id': idx, 'usuario': row[0], 'cancha': row[1], 'dia': row[2], 'horario': row[3]})

    return render_template("admin.html", reservas=reservas)

@app.route("/admin/delete/<int:reserva_id>", methods=['POST'])
def delete_reserva(reserva_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))

    # Leer todas las reservas
    with open('reservas.csv', mode='r', encoding='utf-8') as file:
        reservas = list(csv.reader(file))

    # Eliminar la reserva seleccionada
    if 0 <= reserva_id < len(reservas):
        reservas.pop(reserva_id)

    # Guardar el archivo actualizado
    with open('reservas.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(reservas)

    return redirect(url_for('admin_panel'))

if __name__ == '__main__':
    app.run(debug=True)