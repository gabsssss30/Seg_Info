from flask import Flask, jsonify, render_template, request
import json

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

# Rota pública para mostrar informações auto
@app.route('/assistenciaauto')
def assistencia_auto():
    return render_template('assistenciaauto.html')

# Rota pública para mostrar informações emp
@app.route('/informacoesemp')
def informacoes_emp():
    return render_template('emp.html')

@app.route('/informacoesres')
def informacoes_res():
    return render_template('res.html')

@app.route('/links')
def links():
    return render_template('links.html')

@app.route('/parcelas')
def parcelas():
    return render_template('parcelas.html')

@app.route('/sinistroauto')
def sinistro_auto():
    return render_template('sinistroauto.html')

@app.route('/sinistrores')
def sinistro_res():
    return render_template('sinistrores.html')

@app.route('/coberturasauto')
def coberturas_auto():
    return render_template('coberturasauto.html')

@app.route('/limitesauto')
def limites_auto():
    return render_template('limitesauto.html')

@app.route('/limitesauto24hrs')
def limites_auto24hrs():
    return render_template('limitesauto24hrs.html')

@app.route('/limitesemp24hrs')
def limites_emp24hrs():
    return render_template('limitesemp24hrs.html')

@app.route('/emissaoauto')
def emissaoauto():
    return render_template('emissaoauto.html')
    
ARQUIVO = "static/seguradoras.json"

def carregar():
    with open(ARQUIVO, encoding="utf-8") as f:
        return json.load(f)

def salvar(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/api/dados")
def dados():
    return jsonify(carregar())

@app.post("/api/editar")
def editar():
    req = request.json
    dados = carregar()

    seg = dados["seguradoras"][req["seg"]]
    seg[req["campo"]]["valor"] = req["valor"]
    seg[req["campo"]]["detalhes"] = req["detalhes"]

    salvar(dados)
    return {"ok": True}

if __name__ == '__main__':
    app.run(debug=True)
