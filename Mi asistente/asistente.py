import google.generativeai as genai

# 1. Configuramos la IA con tu llave (Pega tu llave entre las comillas)
genai.configure(api_key="AIzaSyDXv1QsTgnZy0LsTry7iC5itdt4x73poAI")

# 2. Elegimos el modelo de IA
model = genai.GenerativeModel('gemini-1.5-flash')

# 3. Personalidad del asistente (Esto es lo que pedías, que te conozca)
# Aquí es donde empezamos a programar cómo quieres que sea
contexto_personal = """
Eres mi asistente personal. Me conoces bien y eres amable. 
Sabes que me gusta aprender programación desde cero. 
Tu objetivo es ayudarme con mi aplicación y recordarme mis tareas.
"""

# 4. Función para preguntar algo
def hablar_con_asistente(pregunta):
    # Combinamos tu personalidad con la pregunta
    respuesta = model.generate_content(contexto_personal + pregunta)
    print("Asistente:", respuesta.text)

# 5. Probamos el programa
print("--- Mi Asistente Personal está activo ---")
mi_pregunta = input("Tú: ") # Aquí tú escribes lo que quieras
hablar_con_asistente(mi_pregunta)