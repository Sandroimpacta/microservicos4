# app3_reservas/app/controllers/reserva_controller.py

from app.database import db
from app.models.reserva_model import Reserva

def listar_reservas():
    return Reserva.query.all()

def obter_reserva(id):
    return Reserva.query.get(id)

def criar_reserva(data):
    # data deve conter 'num_sala' e 'data' pelo menos
    allowed = {'num_sala', 'lab', 'data', 'turma_id'}
    payload = {k: v for k, v in data.items() if k in allowed}
    nova = Reserva(**payload)
    db.session.add(nova)
    db.session.commit()
    return nova

def atualizar_reserva(id, data):
    reserva = Reserva.query.get(id)
    if not reserva:
        return None
    for key, value in data.items():
        if hasattr(reserva, key):
            setattr(reserva, key, value)
    db.session.commit()
    return reserva

def deletar_reserva(id):
    reserva = Reserva.query.get(id)
    if not reserva:
        return None
    db.session.delete(reserva)
    db.session.commit()
    return True
