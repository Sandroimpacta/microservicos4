# app2_atividades/app/routes/atividade_routes.py

from flask import Blueprint, request, jsonify
from app.database import db
from app.models.atividade_model import Atividade
from datetime import date

atividade_bp = Blueprint("atividade_bp", __name__)

# -----------------------------
# LISTAR TODAS AS ATIVIDADES
# -----------------------------
@atividade_bp.route("/", methods=["GET"])
def listar_atividades():
    """
    Lista todas as atividades
    ---
    tags:
      - Atividades
    responses:
      200:
        description: Lista de atividades
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
    """
    atividades = Atividade.query.all()
    return jsonify([a.to_dict() for a in atividades]), 200

# -----------------------------
# OBTER ATIVIDADE POR ID
# -----------------------------
@atividade_bp.route("/<int:id>", methods=["GET"])
def obter_atividade(id):
    """
    Obtém uma atividade pelo ID
    ---
    tags:
      - Atividades
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Atividade encontrada
      404:
        description: Atividade não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    atividade = Atividade.query.get(id)
    if not atividade:
        return jsonify({"erro": "Atividade não encontrada"}), 404
    return jsonify(atividade.to_dict()), 200

# -----------------------------
# CRIAR NOVA ATIVIDADE
# -----------------------------
@atividade_bp.route("/", methods=["POST"])
def criar_atividade():
    """
    Cria uma nova atividade
    ---
    tags:
      - Atividades
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nome_atividade
            - data_entrega
            - turma_id
            - professor_id
          properties:
            nome_atividade:
              type: string
              example: "Prova de Matemática"
            descricao:
              type: string
              example: "Conteúdo de álgebra"
            peso_porcento:
              type: integer
              example: 10
            data_entrega:
              type: string
              format: date
              example: "2025-11-10"
            turma_id:
              type: integer
              example: 1
            professor_id:
              type: integer
              example: 1
    responses:
      201:
        description: Atividade criada com sucesso
        content:
          application/json:
            schema:
              type: object
              properties:
                id: {type: integer, example: 1}
                nome_atividade: {type: string, example: "Prova de Matemática"}
                descricao: {type: string, example: "Conteúdo de álgebra"}
                peso_porcento: {type: integer, example: 10}
                data_entrega: {type: string, format: date, example: "2025-11-10"}
                turma_id: {type: integer, example: 1}
                professor_id: {type: integer, example: 1}
      500:
        description: Erro interno
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    data = request.get_json()
    try:
        data_entrega = date.fromisoformat(data["data_entrega"])

        nova = Atividade(
            nome_atividade=data.get("nome_atividade"),
            descricao=data.get("descricao"),
            peso_porcento=data.get("peso_porcento", 100),
            data_entrega=data_entrega,
            turma_id=data.get("turma_id"),
            professor_id=data.get("professor_id")
        )
        db.session.add(nova)
        db.session.commit()
        return jsonify(nova.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"erro": str(e)}), 500

# -----------------------------
# ATUALIZAR ATIVIDADE
# -----------------------------
@atividade_bp.route("/<int:id>", methods=["PUT"])
def atualizar_atividade(id):
    """
    Atualiza uma atividade existente
    ---
    tags:
      - Atividades
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nome_atividade: {type: string, example: "Prova Atualizada"}
            descricao: {type: string, example: "Conteúdo atualizado"}
            peso_porcento: {type: integer, example: 15}
            data_entrega: {type: string, format: date, example: "2025-11-12"}
            turma_id: {type: integer, example: 2}
            professor_id: {type: integer, example: 2}
    responses:
      200:
        description: Atividade atualizada com sucesso
        content:
          application/json:
            schema:
              type: object
      404:
        description: Atividade não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    atividade = Atividade.query.get(id)
    if not atividade:
        return jsonify({"erro": "Atividade não encontrada"}), 404

    data = request.get_json()
    atividade.nome_atividade = data.get("nome_atividade", atividade.nome_atividade)
    atividade.descricao = data.get("descricao", atividade.descricao)
    atividade.peso_porcento = data.get("peso_porcento", atividade.peso_porcento)
    if "data_entrega" in data and data["data_entrega"]:
        atividade.data_entrega = date.fromisoformat(data["data_entrega"])
    atividade.turma_id = data.get("turma_id", atividade.turma_id)
    atividade.professor_id = data.get("professor_id", atividade.professor_id)

    db.session.commit()
    return jsonify(atividade.to_dict()), 200

# -----------------------------
# DELETAR ATIVIDADE
# -----------------------------
@atividade_bp.route("/<int:id>", methods=["DELETE"])
def deletar_atividade(id):
    """
    Deleta uma atividade
    ---
    tags:
      - Atividades
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Atividade excluída com sucesso
        content:
          application/json:
            schema:
              type: object
              properties:
                mensagem:
                  type: string
      404:
        description: Atividade não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    atividade = Atividade.query.get(id)
    if not atividade:
        return jsonify({"erro": "Atividade não encontrada"}), 404

    db.session.delete(atividade)
    db.session.commit()
    return jsonify({"mensagem": "Atividade excluída com sucesso"}), 200
