from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def inicio():
    enviado = False

    if request.method == "POST":
        nome = request.form.get("nome")
        email = request.form.get("email")
        mensagem = request.form.get("mensagem")

        # Aqui você pode futuramente salvar em banco de dados
        # ou enviar a mensagem por e-mail.
        print("Nome:", nome)
        print("E-mail:", email)
        print("Mensagem:", mensagem)

        enviado = True

    return render_template("index.html", enviado=enviado)


if __name__ == "__main__":
    app.run(debug=True)