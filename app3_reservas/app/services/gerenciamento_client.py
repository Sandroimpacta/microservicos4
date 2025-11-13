# # app/services/gerenciamento_client.py
# import requests

# BASE_URL = "http://gerenciamento:5001/turmas"

# def validar_turma(turma_id):
#     try:
#         response = requests.get(f"{BASE_URL}/{turma_id}")
#         return response.status_code == 200
#     except Exception:
#         return False



# Coloque esse arquivo dentro de
# app3_reservas/app/services/gerenciamento_client.py

import requests

GERENCIAMENTO_URL = "http://gerenciamento:5000"

def get_turma_by_id(turma_id):
    """
    Faz uma requisição HTTP síncrona ao microserviço de Gerenciamento
    para validar se a turma existe antes de criar/atualizar uma reserva.
    """
    try:
        response = requests.get(f"{GERENCIAMENTO_URL}/turmas/{turma_id}", timeout=5)
        response.raise_for_status()
        return response.json(), 200

    except requests.exceptions.Timeout:
        # Erro de tempo excedido (serviço lento)
        return {"erro": "Tempo de resposta excedido no serviço de gerenciamento."}, 504

    except requests.exceptions.ConnectionError:
        # Serviço fora do ar ou inacessível
        return {"erro": "Serviço de gerenciamento indisponível."}, 503

    except requests.exceptions.HTTPError:
        # Caso a turma não exista (404)
        if response.status_code == 404:
            return {"erro": f"Turma com ID {turma_id} não encontrada."}, 404
        return {"erro": "Erro ao buscar turma no serviço de gerenciamento."}, response.status_code

    except Exception as e:
        # Qualquer outro erro inesperado
        return {"erro": f"Erro interno: {str(e)}"}, 500