# # 🧩 APP2-atividades/app/routes/nota_routes.py

from flask import Blueprint, request, jsonify
from app.database import db
from app.models.nota_model import Nota

nota_bp = Blueprint("nota_bp", __name__)

# -----------------------------
# LISTAR TODAS AS NOTAS
# -----------------------------
@nota_bp.route("/", methods=["GET"])
def listar_notas():
    """
    Lista todas as notas
    ---
    tags:
      - Notas
    responses:
      200:
        description: Lista de notas
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
    """
    notas = Nota.query.all()
    return jsonify([n.to_dict() for n in notas]), 200

# -----------------------------
# OBTER NOTA POR ID
# -----------------------------
@nota_bp.route("/<int:id>", methods=["GET"])
def obter_nota(id):
    """
    Obtém uma nota pelo ID
    ---
    tags:
      - Notas
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Nota encontrada
      404:
        description: Nota não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    nota = Nota.query.get(id)
    if not nota:
        return jsonify({"erro": "Nota não encontrada"}), 404
    return jsonify(nota.to_dict()), 200

# -----------------------------
# CRIAR NOVA NOTA
# -----------------------------
@nota_bp.route("/", methods=["POST"])
def criar_nota():
    """
    Cria uma nova nota
    ---
    tags:
      - Notas
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nota
            - aluno_id
            - atividade_id
          properties:
            nota:
              type: number
              example: 8.5
            aluno_id:
              type: integer
              example: 1
            atividade_id:
              type: integer
              example: 1
    responses:
      201:
        description: Nota criada com sucesso
        content:
          application/json:
            schema:
              type: object
              properties:
                id: {type: integer, example: 1}
                nota: {type: number, example: 8.5}
                aluno_id: {type: integer, example: 1}
                atividade_id: {type: integer, example: 1}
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
        nova_nota = Nota(
            nota=data.get("nota"),
            aluno_id=data.get("aluno_id"),
            atividade_id=data.get("atividade_id")
        )
        db.session.add(nova_nota)
        db.session.commit()
        return jsonify(nova_nota.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"erro": str(e)}), 500

# -----------------------------
# ATUALIZAR NOTA
# -----------------------------
@nota_bp.route("/<int:id>", methods=["PUT"])
def atualizar_nota(id):
    """
    Atualiza uma nota existente
    ---
    tags:
      - Notas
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
            nota: {type: number, example: 9.0}
            aluno_id: {type: integer, example: 1}
            atividade_id: {type: integer, example: 1}
    responses:
      200:
        description: Nota atualizada com sucesso
        content:
          application/json:
            schema:
              type: object
      404:
        description: Nota não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    nota = Nota.query.get(id)
    if not nota:
        return jsonify({"erro": "Nota não encontrada"}), 404

    data = request.get_json()
    nota.nota = data.get("nota", nota.nota)
    nota.aluno_id = data.get("aluno_id", nota.aluno_id)
    nota.atividade_id = data.get("atividade_id", nota.atividade_id)

    db.session.commit()
    return jsonify(nota.to_dict()), 200

# -----------------------------
# DELETAR NOTA
# -----------------------------
@nota_bp.route("/<int:id>", methods=["DELETE"])
def deletar_nota(id):
    """
    Deleta uma nota
    ---
    tags:
      - Notas
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Nota excluída com sucesso
        content:
          application/json:
            schema:
              type: object
              properties:
                mensagem:
                  type: string
      404:
        description: Nota não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro:
                  type: string
    """
    nota = Nota.query.get(id)
    if not nota:
        return jsonify({"erro": "Nota não encontrada"}), 404

    db.session.delete(nota)
    db.session.commit()
    return jsonify({"mensagem": "Nota excluída com sucesso"}), 200
