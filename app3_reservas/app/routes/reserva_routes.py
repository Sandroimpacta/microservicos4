# app3_reservas/app/routes/reserva_routes.py
from flask import Blueprint, jsonify, request
from app.database import db
from app.models.reserva_model import Reserva
from datetime import date

reserva_bp = Blueprint("reserva_bp", __name__)

# 📘 LISTAR TODAS AS RESERVAS
@reserva_bp.route("/", methods=["GET"])
def listar_reservas():
    """
    Lista todas as reservas
    ---
    tags:
      - Reservas
    responses:
      200:
        description: Lista de reservas
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
                properties:
                  id: {type: integer}
                  num_sala: {type: integer}
                  lab: {type: boolean}
                  data: {type: string, format: date}
                  turma_id: {type: integer}
    """
    reservas = Reserva.query.all()
    return jsonify([r.to_dict() for r in reservas]), 200


# 📘 OBTER RESERVA POR ID
@reserva_bp.route("/<int:id>", methods=["GET"])
def obter_reserva(id):
    """
    Obtém uma reserva pelo ID
    ---
    tags:
      - Reservas
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Reserva encontrada
      404:
        description: Reserva não encontrada
        content:
          application/json:
            schema:
              type: object
              properties:
                erro: {type: string}
    """
    reserva = Reserva.query.get(id)
    if not reserva:
        return jsonify({"erro": "Reserva não encontrada"}), 404
    return jsonify(reserva.to_dict()), 200


# 📘 CRIAR NOVA RESERVA
@reserva_bp.route("/", methods=["POST"])
def criar_reserva():
    """
    Cadastra uma nova reserva
    ---
    tags:
      - Reservas
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - num_sala
            - lab
            - data
            - turma_id
          properties:
            num_sala:
              type: integer
              example: 101
            lab:
              type: boolean
              example: true
            data:
              type: string
              format: date
              example: "2025-11-10"
            turma_id:
              type: integer
              example: 1
    responses:
      201:
        description: Reserva criada com sucesso
      500:
        description: Erro interno
    """
    try:
        data_json = request.get_json()

        # ✅ Converter string ISO para objeto date
        data_reserva = date.fromisoformat(data_json.get("data"))

        nova_reserva = Reserva(
            num_sala=data_json.get("num_sala"),
            lab=data_json.get("lab", False),
            data=data_reserva,
            turma_id=data_json.get("turma_id")
        )

        db.session.add(nova_reserva)
        db.session.commit()
        return jsonify(nova_reserva.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"erro": str(e)}), 500


# 📘 ATUALIZAR RESERVA
@reserva_bp.route("/<int:id>", methods=["PUT"])
def atualizar_reserva(id):
    """
    Atualiza uma reserva existente
    ---
    tags:
      - Reservas
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            num_sala:
              type: integer
              example: 202
            lab:
              type: boolean
              example: false
            data:
              type: string
              format: date
              example: "2025-12-01"
            turma_id:
              type: integer
              example: 2
    responses:
      200:
        description: Reserva atualizada com sucesso
      404:
        description: Reserva não encontrada
      500:
        description: Erro interno
    """
    reserva = Reserva.query.get(id)
    if not reserva:
        return jsonify({"erro": "Reserva não encontrada"}), 404

    try:
        data_json = request.get_json()
        reserva.num_sala = data_json.get("num_sala", reserva.num_sala)
        reserva.lab = data_json.get("lab", reserva.lab)

        # ✅ Atualiza data se enviada
        if "data" in data_json and data_json["data"]:
            reserva.data = date.fromisoformat(data_json["data"])

        reserva.turma_id = data_json.get("turma_id", reserva.turma_id)

        db.session.commit()
        return jsonify(reserva.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"erro": str(e)}), 500


# 📘 DELETAR RESERVA
@reserva_bp.route("/<int:id>", methods=["DELETE"])
def deletar_reserva(id):
    """
    Exclui uma reserva
    ---
    tags:
      - Reservas
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Reserva excluída com sucesso
      404:
        description: Reserva não encontrada
    """
    reserva = Reserva.query.get(id)
    if not reserva:
        return jsonify({"erro": "Reserva não encontrada"}), 404

    db.session.delete(reserva)
    db.session.commit()
    return jsonify({"mensagem": "Reserva excluída com sucesso"}), 200



