from app import app

def test_health_ok():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["aluno_id"] == "aluno-8819"

def test_eventos_400_sem_id():
    client = app.test_client()
    resp = client.post("/iot/eventos", json={"device_id": "sensor-8819", "temperatura_c": 25.0})
    assert resp.status_code == 400

def test_eventos_200_valido():
    client = app.test_client()
    resp = client.post(
        "/iot/eventos",
        json={"event_id": "evt-8819-1", "device_id": "sensor-8819", "temperatura_c": 25.0},
    )
    assert resp.status_code == 200
