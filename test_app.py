from app import app

def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    # Falha proposital para evidenciar a barreira de CI (corrigir para aluno-8819 no Passo 3)
    assert data["aluno_id"] == "aluno-0000"
