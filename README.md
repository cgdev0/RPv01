# RPv01
Simple program made as a university project. It is done in Python with Flask and CSV files. It is about making padel reservations through an HTML5 web interface. It has a basic login and register system, saving the data in a CSV file. The admin user is a constant already registered in the system.

## Resumen

RPv01 es una aplicación web desarrollada en Python con Flask que permite a los usuarios registrarse, iniciar sesión y reservar canchas de pádel de manera sencilla y eficiente. El sistema está pensado tanto para clubes como para jugadores, facilitando la gestión de reservas y el acceso a la información de disponibilidad de las canchas.

### Funcionalidades implementadas

- **Registro de usuarios:** Los usuarios pueden crear una cuenta proporcionando su nombre y contraseña.
- **Inicio de sesión:** Acceso seguro mediante autenticación con nombre y contraseña.
- **Reserva de canchas:**  
  - Selección de cancha (Cancha 1, Cancha 2, Cancha 3).
  - Selección de día y horario disponible mediante menús desplegables.
  - Al reservar, la información se almacena en un archivo `reservas.csv` (usuario, cancha, día y horario).
  - Al ingresar como administrador se pueden eliminar las reservas que se deseen.
- **Visualización del usuario:** El nombre del usuario aparece en la parte superior izquierda de cada página tras iniciar sesión.
- **Mensajes emergentes:** Confirmaciones y errores se muestran mediante popups (alertas).
- **Página de inicio decorada:** Home con información sobre el pádel y el club, y video de fondo.
- **Diseño responsivo:** Uso de Bootstrap y estilos personalizados para una experiencia visual agradable.

## Cómo ejecutar

1. Instala las dependencias necesarias:
   ```
   pip install flask
   ```
2. Ejecuta el servidor Flask:
   ```
   python app.py
   ```
3. Accede a la aplicación en [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

**Autores:**  
Carlos Gamboa y Santiago Sandoval  
2025
