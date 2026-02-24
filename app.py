from flask import Flask, render_template, request

app = Flask(__name__)

def calcular_luhn(numero_base):
    digits = [int(d) for d in numero_base]
    digits.append(0)
    digits = digits[::-1]

    for i in range(1, len(digits), 2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9

    suma = sum(digits)
    return (10 - (suma % 10)) % 10

@app.route("/", methods=["GET", "POST"])
def index():
    resultados = []
    error = None

    if request.method == "POST":
        prefijo = request.form.get("prefijo")

        if not prefijo.isdigit() or len(prefijo) not in (11, 12):
            error = "Prefijo inválido (11 o 12 dígitos)"
        else:
            digitos_variables = 15 - len(prefijo)
            total = 10 ** digitos_variables

            for i in range(total):
                sufijo = f"{i:0{digitos_variables}d}"
                base = prefijo + sufijo
                digito = calcular_luhn(base)
                numero_final = base + str(digito)
                resultados.append(numero_final)

    return render_template("index.html", resultados=resultados, error=error)

if __name__ == "__main__":
    app.run(debug=True)