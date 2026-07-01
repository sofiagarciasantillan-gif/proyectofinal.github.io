from flask import Flask, render_template, request

app = Flask(__name__)

preguntas = [

    {
        "pregunta": "¿Cuál es la capital de Argentina?",
        "opciones": [
            "Rosario",
            "Salta",
            "Buenos Aires",
            "Chubut"
        ],
        "correcta": "Buenos Aires"
    },

    {
        "pregunta": "¿Qué animal es conocido como el rey de la selva?",
        "opciones": [
            "Tigre",
            "Leon",
            "Elefante",
            "Oso"
        ],
        "correcta": "Leon"
    },

    {
        "pregunta": "¿Cuál es el país más grande del mundo?",
        "opciones": [
            "China",
            "Canadá",
            "Rusia",
            "Estados Unidos"
        ],
        "correcta": "Rusia"
    },

    {
        "pregunta": "¿cuál es el océano más grande del mundo?",
        "opciones": [
            "Atlántico",
            "Ártico",
            "Índico",
            "Pacífico"
        ],
        "correcta": "Pacífico"
    },

    {
        "pregunta": "¿Qué animal puede dormir hasta 20 horas al día?",
        "opciones": [
            "Koala",
            "Caballo",
            "Jirafa",
            "Gato"
        ],
        "correcta": "Koala"
    },

    {
        "pregunta": "¿Cuál es el animal terrestre más rápido?",
        "opciones": [
            "León",
            "Antílope",
            "Guepardo",
            "Tigre"
        ],
        "correcta": "Guepardo"
    },

    {
        "pregunta": "¿Qué mamífero pone huevos?",
        "opciones": [
            "Delfín",
            "Ornitorrinco",
            "Murciélago",
            "Foca"
        ],
        "correcta": "Ornitorrinco"
    },

    {
        "pregunta": "¿Cuál es el planeta más cercano al Sol?",
        "opciones": [
            "Mercurio",
            "Venus",
            "Marte",
            "Tierra"
        ],
        "correcta": "Mercurio"
    },

    {
        "pregunta": "¿Qué planeta es conocido como el planeta rojo?",
        "opciones": [
            "Júpiter",
            "Saturno",
            "Neptuno",
            "Marte"
        ],
        "correcta": "Marte"
    },

    {
        "pregunta": "¿Cómo se llama el juguete vaquero de Toy Story?",
        "opciones": [
            "Buzz",
            "Woody",
            "Rex",
            "Andy"
        ],
        "correcta": "Woody"
    },

    {
        "pregunta": "¿Quién vive en una piña debajo del mar?",
        "opciones": [
            "Don Cangrejo",
            "Patricio",
            "Bob Esponja",
            "Patricio"
        ],
        "correcta": "Bob Esponja"
    },

]

numero_pregunta = 0
errores = 0

@app.route("/", methods=["GET", "POST"])
def inicio():

    global numero_pregunta
    global errores

    mensaje = ""

    if request.method == "POST":

        respuesta = request.form.get("respuesta")

        if respuesta == preguntas[numero_pregunta]["correcta"]:

            mensaje = "¡Correcto!"

            numero_pregunta += 1

        elif respuesta is None: 
            mensaje = "Seleccioná una opcion."

        else:

            mensaje = "Incorrecto. Intentá de nuevo."

            errores +=1

    if errores >= 5:

        return render_template(
        "perdiste.html",
        )

    if numero_pregunta >= len(preguntas):

        return render_template(
            "final.html",
        )
    
    

    return render_template(
        "index.html",
        pregunta=preguntas[numero_pregunta]["pregunta"],
        opciones=preguntas[numero_pregunta]["opciones"],
        mensaje= mensaje,
        errores=errores
    )

if __name__ == "__main__":
    app.run(debug=True)