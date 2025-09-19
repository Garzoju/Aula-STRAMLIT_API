# pip install flask_sqlalchemy
# permite a conexao da API com o banco de dados
# FLASK - PERMITE A CRIAÇÃO DE API COM PYTHON
# Response e Request -> Requisição
from flask import Flask, Response, request
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask('carros')

# Rasyrear as modificaçóes realizadas
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True

# Configuração de conexão com o banco de dados
# %40 -> faz o papel do @
# 1 - Usuario (root) 2- Senha (senai%40134) 3- localhost(127.0.0.1) 4- nome do banco
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40134@127.0.0.1/db_carro'  # caminho da conexão

mybd = SQLAlchemy(app)

# Classe para definir o modelo dos dados que correspondem a tabela do banco de dados
class Carros(mybd.Model):
    __tablename__ = 'tb_carro'  # Define o nome da tabela
    id_carro = mybd.Column(mybd.Integer, primary_key=True)
    marca = mybd.Column(mybd.String(255))
    modelo = mybd.Column(mybd.String(255))
    ano = mybd.Column(mybd.String(255))
    cor = mybd.Column(mybd.String(255))
    valor= mybd.Column(mybd.String(255))
    numero_Vendas = mybd.Column(mybd.String(255))

# Esse metodo to_json vai ser usado para converter o objeto para JSON
    def to_json(self):
        return {
            "id_carro": self.id_carro,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "cor": self.cor,
            "valor": float(self.valor),
            "numero_Vendas": self.numero_Vendas
        }
# ---------------------------------------------
# METODO 1 - GET
@app.route('/carros', methods=['GET'])
def seleciona_carro():
    carro_selecionado = Carros.query.all()
    # Executa uma consulta no banco de dados (SELECT * FROM tb_carros)
    carro_json = [carro.to_json()
                  for carro in carro_selecionado]

    return gera_resposta(200, "Lista de Carros", carro_json)

# ---------------------------------------------
# METODO 2 - GET (POR ID)
@app.route('/carros/<id_carro_pam>', methods=['GET'])
def seleciona_carro_id(id_carro_pam):
    carro_selecionado = Carros.query.filter_by(id_carro=id_carro_pam).first()
    # SELECT * FROM tb_carro WHERE id_carro = 5
    carro_json = carro_selecionado.to_json()

    return gera_resposta(200, carro_json, 'Carro Encontrado!')

    # ---------------
# METODO 3 - (POST) CRIAÇÃO
@app.route('/carros', methods=['POST'])

def criar_carro():
    requisicao = request.get_json()

    try:
        carro = Carros(
            id_carro = requisicao['id_carro'],
            marca = requisicao['marca'],
            modelo = requisicao['modelo'],
            ano = requisicao['ano'],
            cor = requisicao['cor'],
            valor = requisicao['valor'],
            numero_Vendas = requisicao['numero_Vendas']
        )

        mybd.session.add(carro)
        # Adiciona ao banco
        mybd.session.commit()
        # Salva as alterações

        return gera_resposta(201, carro.to_json(), 'Carro Criado com Sucesso!')
    except Exception as e:
        print ('Erro', e) 
        return gera_resposta(400, {}, 'Erro ao Cadastrar!')

# METODO 4 - EXCLUIR (DELETE)
@app.route('/carros/<id_carro_pam>', methods=['DELETE'])
def deleta_carro(id_carro_pam):
    carro = Carros.query.filter_by(id_carro = id_carro_pam).first()
    
    try:
        mybd.session.delete(carro)
        mybd.session.commit()
        return gera_resposta(200, carro.to_json(), 'Carro Deletado com Sucesso!')

    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'Erro ao Deletar Carro!')  


# METODO 5 - ATUALIZAR (PUT)
@app.route('/carros/<id_carro_pam>', methods=['PUT'])
def atualiza_carro(id_carro_pam):
    carro = Carros.query.filter_by(id_carro = id_carro_pam).first()
    requisicao = request.get_json()

    try:
        if ('marca' in requisicao):
            carro.marca = requisicao['marca']

        if ('modelo' in requisicao):
            carro.modelo = requisicao['modelo']

        if ('ano' in requisicao):
            carro.ano = requisicao['ano']

        if ('cor' in requisicao):
            carro.cor = requisicao['cor']

        if ('valor' in requisicao):
            carro.valor = requisicao['valor']

        if ('numero_Vendas' in requisicao):
            carro.numero_Vendas = requisicao['numero_Vendas']

        mybd.session.add(carro)
        mybd.session.commit()
        
        return gera_resposta(200, carro.to_json(), 'Carro Atualizado com Sucesso!')

    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'Erro ao Atualizar Carro!')



    # RESPOSTA PADRÃO
        # - status (200,201)
        # nome do conteudo
        # conteudo
        # mensagem (opcional)
def gera_resposta(status, conteudo, mensagem=False):
    body = {}
    body["Lista Carro"] = conteudo
    if(mensagem):
        body['mensagem'] = mensagem
    
    return Response(json.dumps(body), status=status, mimetype="application/json")
# Dumps - Converte o dicionario (body) para JSON (json.dumps)


app.run(port=5000, host='localhost', debug=True)