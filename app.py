
from flask import Flask, render_template, request, jsonify

from chat_engine.chatbot import process_question



app = Flask(__name__)



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/ask", methods=["POST"])
def ask():

    try:
       
        data = request.get_json()

       
        question = data.get("question", "").strip()

       
        if not question:
            return jsonify({
                "answer": "Veuillez saisir une question."
            }), 400

        
        answer = process_question(question)

       
        return jsonify({
            "answer": answer
        })

    except Exception as error:

        print("Erreur :", error)

        return jsonify({
            "answer": "Une erreur est survenue lors du traitement de votre question."
        }), 500



if __name__ == "__main__":
    app.run(debug=True)
