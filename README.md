#Calculadora de Média 
Nela podemos Adicionar ou remover quantas notas 
forem necessárias e o resultado aparece logo abaixo 
é um projeto bem simples pra testar o conhecimento em
HTML,CSS, python com flask e um pouquinho de JavaScript.
➗📏
Segue abaixo os códigos HTML,JavaScript,Flask e CSS

HTML e um pouco de JavaScript 

<!DOCTYPE html>
<html lang="pt-BR">
<head> <title>Calculador de Média Escolar</title>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="stylesheet" href="calculadordemediaescolar.style.css">
</head>
<body>
    <section>
        <h1><b>Calculador de Média Escolar</b></h1>
        <form id="media-form" onsubmit="calcularMedia(event)">
            <button type="button" class="botao-menu" onclick="adicionarNota()"><br>+</br><b> Adicionar mais uma Nota</b></button>
            <button type="button" class="botao-menu" onclick="removerNota()"><br>-</br><b>Remover última Nota </b></button>
            <div id="caixinha-notas">
            </div>
            <button type="submit"><b>Calcular Média</b></button>
        </form>
        <div id="resultado"></div>
    </section>
    <script>
    function adicionarNota(){   

        let caixinha = document.getElementById("caixinha-notas");
        let quantidade = caixinha.querySelectorAll("input").length + 1;

        let novoLabel = document.createElement("label");
        novoLabel.innerText = "Nota " + quantidade + ":";
        let novoInput = document.createElement("input");
        novoInput.type = "number";
        novoInput.name = "nota" + quantidade;
        caixinha.appendChild(novoLabel);
        caixinha.appendChild(novoInput);
    }

    function removerNota(){
        let caixinha = document.getElementById("caixinha-notas");
        let inputs = caixinha.querySelectorAll("input");
        if(inputs.length > 1){
            caixinha.removeChild(inputs[inputs.length - 1]);
            caixinha.removeChild(caixinha.lastChild);
        } 
    }   
   async function calcularMedia(event) {
         event.preventDefault();
         let form = document.getElementById("media-form");
         let dados = new FormData(form);
         let resposta = await fetch("/calcular", {method: "POST", body: dados});
         let resultado = await resposta.json();
         document.getElementById("resultado").innerText = "Média: " + resultado.media;
        }
                
</script>
</body>
</html>

CSS

*{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body{ 
    background-color: #000000;
    font-family: Roboto, sans-serif;
    margin: 25px;
    padding: 25px; 
    
}

body {
    display: flex;
    justify-content: center;
    align-items: center;
   min-height: 100vh;
}

body {
    background: linear-gradient(to bottom,black,#13520c);
}
section{  
    border: 2px solid #ffffff;
    background-color: #1e1d1d;
    border-radius: 15px;
    box-shadow: 0px 0px 20px #ffff(255, 255, 255, 0.5);
    padding: 60px;
    width: 900px;
    margin: auto;
}


label{
    font-family: 'Nunito', sans-serif;
    color: #1f9312;
    display: block;
    font-size: 18px;
    margin-bottom: 10px;
}

h1{
    font-family: 'Times New Roman', Times, serif;
    color: #ffffff;
    font-size: 24px;
    margin-bottom: 20px;
    text-align: center;
    letter-spacing: 2px;
    text-transform: uppercase;
}

input[type="number"]{
    font-family: 'Georgia',serif;
    border: 2px solid Color #00ff00;
    border-radius: 10px;
    font-size: 16px;
    padding: 10px;
    width: 100%;

}

input[type="number"]:focus{
    border-color: #00ff00;
    outline: none;
}

button{
    font-family: 'Poppins', sans-serif;
    background-color: #146f17;
    border: none;
    border-radius: 5px;
    color: white;
    cursor: pointer;
    font-size: 16px;
    margin-top: 10px;
    padding: 10px;
    width: 100%;
}
form{
    display: flex;
    flex-direction: column;
    gap: 10px;
    font-family: 'Times New Roman', Times, serif;
}

button:hover{
    background-color: #4a6e46;
}

div{
    color: #ffffff;
    font-size: 18px;
    margin-top: 20px;
    text-align: center;
}

Phyton com Flask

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

<img width="959" height="539" alt="Captura de tela 2026-12-23 180650" src="https://github.com/user-attachments/assets/3ed5bed7-9d52-4856-aa39-d948f5466504" />

<img width="959" height="537" alt="Captura de tela 2026-12-23 181146 (1)" src="https://github.com/user-attachments/assets/46bc9bb2-9bb0-48ed-9a36-e04652b0fa4a" />

<img width="959" height="539" alt="Captura de tela 2026-12-23 183531 (1)" src="https://github.com/user-attachments/assets/e5552ae9-2273-423f-bf2a-332511b9fead" />
