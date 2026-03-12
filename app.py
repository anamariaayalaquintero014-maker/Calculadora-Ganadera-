from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculadora():

    resultado = ""

    if request.method == "POST":
        animal = request.form["animal"]

        if animal == "vaca":
            vacas = int(request.form["vacas"])
            litros = float(request.form["litros"])
            precio = float(request.form["precio"])
            gastos = float(request.form["gastos_vaca"])

            produccion_leche = vacas * litros
            ingresos = produccion_leche * precio
            ganancia = ingresos - gastos

            resultado = f"""
            <h2>Resumen de Producción - Vacas</h2>
            Producción de leche: {produccion_leche} litros/día<br>
            Ingresos: ${ingresos}<br>
            Ganancia neta: ${ganancia}<br>
            """

        elif animal == "cerdo":
            cerdos = int(request.form["cerdos"])
            lechones_anual = float(request.form["lechones_anual"])
            precio_lechon = float(request.form["precio_lechon"])
            gastos = float(request.form["gastos_cerdo"])

            ingresos = lechones_anual * precio_lechon
            ganancia = ingresos - gastos

            resultado = f"""
            <h2>Resumen de Producción - Cerdos</h2>
            Total cerdos: {cerdos}<br>
            Producción anual de lechones: {lechones_anual}<br>
            Ingresos: ${ingresos}<br>
            Ganancia neta: ${ganancia}<br>
            """

        elif animal == "gallina":
            gallinas = int(request.form["gallinas"])
            huevos_dia = float(request.form["huevos_dia"])
            precio_huevo = float(request.form["precio_huevo"])
            gastos = float(request.form["gastos_gallina"])

            huevos_dia_total = gallinas * huevos_dia
            huevos_mes = huevos_dia_total * 30
            ingresos = huevos_mes * precio_huevo
            ganancia = ingresos - gastos

            resultado = f"""
            <h2>Resumen de Producción - Gallinas</h2>
            Total gallinas: {gallinas}<br>
            Huevos por día: {huevos_dia_total}<br>
            Producción mensual: {huevos_mes}<br>
            Ingresos: ${ingresos}<br>
            Ganancia neta: ${ganancia}<br>
            """

    return f"""
    <html>
    <head>
    <title>Calculadora Ganadera</title>
    <style>
    body {{
        margin:0;
        font-family: Arial;
        background-image: url("https://images.unsplash.com/photo-1500595046743-cd271d694d30");
        background-size: cover;
        background-position: center;
    }}
    .contenedor {{
        display:flex;
        justify-content:center;
        align-items:center;
        height:100vh;
    }}
    .caja {{
        background: rgba(255,255,255,0.9);
        padding:40px;
        border-radius:10px;
        width:400px;
        box-shadow:0px 0px 15px rgba(0,0,0,0.3);
    }}
    h1 {{
        text-align:center;
        color:#2e7d32;
    }}
    label {{
        font-weight:bold;
        color:#333;
    }}
    input, select {{
        width:100%;
        padding:8px;
        margin-top:5px;
        margin-bottom:15px;
        border-radius:5px;
        border:1px solid #ccc;
    }}
    button {{
        width:100%;
        padding:10px;
        background:#2e7d32;
        color:white;
        border:none;
        border-radius:5px;
        font-size:16px;
        cursor:pointer;
    }}
    button:hover {{
        background:#1b5e20;
    }}
    .resultado {{
        margin-top:20px;
        padding:10px;
        background:#e8f5e9;
        border-radius:5px;
        color:#1b5e20;
        font-weight:bold;
    }}
    </style>
    <script>
    function mostrarCampos() {{
        let animal = document.getElementById("animal").value;
        document.getElementById("campos_vaca").style.display = (animal === "vaca") ? "block" : "none";
        document.getElementById("campos_cerdo").style.display = (animal === "cerdo") ? "block" : "none";
        document.getElementById("campos_gallina").style.display = (animal === "gallina") ? "block" : "none";
    }}
    </script>
    </head>
    <body>
    <div class="contenedor">
    <div class="caja">
    <h1>Calculadora Ganadera</h1>
    <form method="post">
        <label>Selecciona el animal</label>
        <select id="animal" name="animal" onchange="mostrarCampos()" required>
            <option value="">-- Selecciona --</option>
            <option value="vaca">Vaca</option>
            <option value="cerdo">Cerdo</option>
            <option value="gallina">Gallina</option>
        </select>

        <div id="campos_vaca" style="display:none;">
            <label>Número de vacas</label>
            <input type="number" name="vacas">
            <label>Litros por vaca</label>
            <input type="number" step="any" name="litros">
            <label>Precio por litro</label>
            <input type="number" step="any" name="precio">
            <label>Gastos diarios</label>
            <input type="number" step="any" name="gastos_vaca">
        </div>

        <div id="campos_cerdo" style="display:none;">
            <label>Número de cerdos</label>
            <input type="number" name="cerdos">
            <label>Lechones por año</label>
            <input type="number" step="any" name="lechones_anual">
            <label>Precio por lechón</label>
            <input type="number" step="any" name="precio_lechon">
            <label>Gastos diarios</label>
            <input type="number" step="any" name="gastos_cerdo">
        </div>

        <div id="campos_gallina" style="display:none;">
            <label>Número de gallinas</label>
            <input type="number" name="gallinas">
            <label>Huevos por día</label>
            <input type="number" step="any" name="huevos_dia">
            <label>Precio por huevo</label>
            <input type="number" step="any" name="precio_huevo">
            <label>Gastos diarios</label>
            <input type="number" step="any" name="gastos_gallina">
        </div>

        <button type="submit">Calcular</button>
    </form>
    <div class="resultado">{resultado}</div>
    </div>
    </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
