from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculadora():
    resultado = ""

    if request.method == "POST":
        vacas = float(request.form["vacas"])
        litros = float(request.form["litros"])
        precio = float(request.form["precio"])
        gastos = float(request.form["gastos"])

        produccion_total = vacas * litros
        ingresos = produccion_total * precio
        ganancia = ingresos - gastos

        resultado = f"""
        Producción total: {produccion_total} litros<br>
        Ingresos: ${ingresos}<br>
        Ganancia neta: ${ganancia}
        """

    return f"""
    <h1>Calculadora Ganadera</h1>
    <form method="post">
        Número de vacas: <input type="number" name="vacas" required><br><br>
        Litros por vaca: <input type="number" step="any" name="litros" required><br><br>
        Precio por litro: <input type="number" step="any" name="precio" required><br><br>
        Gastos diarios: <input type="number" step="any" name="gastos" required><br><br>
        <button type="submit">Calcular</button>
    </form>
    <br>
    {resultado}
    """

if __name__ == "__main__":
    app.run(debug=True)