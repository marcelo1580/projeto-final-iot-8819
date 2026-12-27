import json
import os
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
RESUMO_PATH = Path(os.getenv("RESUMO_IOT_PATH", "resumo_iot_8819.json"))
DLQ_PATH = Path(os.getenv("DLQ_IOT_PATH", "dlq_8819.jsonl"))

def avaliar_risco_ia(resumo: dict, total_dlq: int) -> dict:
    temp = resumo.get("ultima_temperatura_c")
    alertas = resumo.get("alertas_temperatura_alta", 0)
    if isinstance(temp, (int, float)) and temp >= 38.0:
        nivel = "ALTO"
    elif alertas > 0 or total_dlq > 0:
        nivel = "MODERADO_COM_RUIDO"
    else:
        nivel = "NORMAL"
    return {
        "modelo": "heuristica-anomalia-iot-v1",
        "nivel_risco": nivel,
        "telemetria_valida": resumo.get("total_validos_processados", 0),
        "eventos_dlq": total_dlq,
    }

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"aluno_id": "aluno-8819", "status": "ok"}), 200

@app.route("/iot/resumo", methods=["GET"])
def iot_resumo():
    if RESUMO_PATH.exists():
        return jsonify(json.loads(RESUMO_PATH.read_text(encoding="utf-8"))), 200
    return jsonify({"aluno_id": "aluno-8819", "device_id": "sensor-8819", "status": "sem_resumo"}), 404

@app.route("/iot/analise", methods=["GET"])
def iot_analise():
    resumo = json.loads(RESUMO_PATH.read_text(encoding="utf-8")) if RESUMO_PATH.exists() else {}
    linhas_dlq = DLQ_PATH.read_text(encoding="utf-8").splitlines() if DLQ_PATH.exists() else []
    total_dlq = len([l for l in linhas_dlq if l.strip()])
    return jsonify({
        "aluno_id": "aluno-8819",
        "device_id": "sensor-8819",
        "resumo": resumo,
        "diagnostico_ia": avaliar_risco_ia(resumo, total_dlq),
    }), 200

@app.route("/iot/eventos", methods=["POST"])
def iot_eventos():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"erro": "payload_invalido", "detalhe": "JSON object esperado"}), 400
    event_id = payload.get("event_id")
    if not isinstance(event_id, str) or not event_id.strip():
        return jsonify({"erro": "event_id_ausente"}), 400
    if payload.get("device_id") != "sensor-8819":
        return jsonify({"erro": "device_id_invalido"}), 400
    temp = payload.get("temperatura_c")
    if not isinstance(temp, (int, float)) or isinstance(temp, bool):
        return jsonify({"erro": "temperatura_invalida"}), 400
    return jsonify({"status": "aceito", "event_id": event_id, "device_id": "sensor-8819"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
