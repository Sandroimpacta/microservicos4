# reservas/app/models/reserva_model.py

from app.database import db

class Reserva(db.Model):
    __tablename__ = 'Reservas'
    
    id = db.Column(db.Integer, primary_key=True)
    num_sala = db.Column(db.Integer, nullable=False)
    lab = db.Column(db.Boolean, default=False)
    data = db.Column(db.Date, nullable=False)
    turma_id = db.Column(db.Integer, nullable=False)  # FK to Turma in gerenciamento - stored as integer

    def to_dict(self):
        return {
            "id": self.id,
            "num_sala": self.num_sala,
            "lab": bool(self.lab),
            "data": self.data.isoformat(),
            "turma_id": self.turma_id
        }