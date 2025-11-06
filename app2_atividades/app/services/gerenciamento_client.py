# atividades/app/services/gerenciamento_client.py

import requests

class GerenciamentoClient:
    BASE_URL = "http://localhost:5000"  # endpoint do APP1 (Gerenciamento)

    @staticmethod
    def turma_exists(turma_id):
        try:
            r = requests.get(f"{GerenciamentoClient.BASE_URL}/turmas/{turma_id}", timeout=2)
            return r.status_code == 200
        except requests.RequestException:
            return False

    @staticmethod
    def professor_exists(professor_id):
        try:
            r = requests.get(f"{GerenciamentoClient.BASE_URL}/professores/{professor_id}", timeout=2)
            return r.status_code == 200
        except requests.RequestException:
            return False

    @staticmethod
    def aluno_exists(aluno_id):
        try:
            r = requests.get(f"{GerenciamentoClient.BASE_URL}/alunos/{aluno_id}", timeout=2)
            return r.status_code == 200
        except requests.RequestException:
            return False