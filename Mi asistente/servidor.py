# Importamos una herramienta para crear una web simple
from flask import Flask, jsonify

# Creamos la aplicación
app = Flask(__name__)

# Definimos una "Ruta". Es la dirección que tu celular visitará.
@app.route('/')
def inicio():
    return "¡Hola! Soy tu asistente personal conectada desde la PC."

# Iniciamos el servidor
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
    