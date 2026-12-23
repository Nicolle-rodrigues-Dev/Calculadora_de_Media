from flask import Flask, render_template, request, jsonify

app = Flask(__name__, static_folder='templates',static_url_path='')


@app.route('/')
def inicio():
    return render_template('calculadordemediaescolar.index.html')


@app.route('/calcular', methods=['POST'])
def calcular():
    notas = []

    for nome, valor in request.form.items():
        if nome.startswith('nota') and valor:
            notas.append(float(valor))
        
    if not notas:
        return jsonify({'erro': 'Informe pelo menos uma nota'}), 400

    media = sum(notas) / len(notas)
    return jsonify({'media': round(media, 2)})      
if __name__ == '__main__':
        app.run(debug=True)