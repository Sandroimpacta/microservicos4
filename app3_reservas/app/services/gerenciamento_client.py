# app/services/gerenciamento_client.py
import requests

BASE_URL = "http://gerenciamento:5001/turmas"

def validar_turma(turma_id):
    try:
        response = requests.get(f"{BASE_URL}/{turma_id}")
        return response.status_code == 200
    except Exception:
        return False
