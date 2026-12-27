import json, random, uuid
from datetime import datetime, timezone

DEVICE_ID = "sensor-8819"

def gerar_evento(event_id=None, temp=None, umid=None):
    return {
        "event_id": event_id or str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": temp if temp is not None else round(random.uniform(18.0, 42.0), 2),
        "umidade_pct": umid if umid is not None else round(random.uniform(30.0, 85.0), 1),
    }

def construir_lote():
    evs = [gerar_evento() for _ in range(3)]
    dup = dict(evs[0])
    inv = {"device_id": DEVICE_ID, "timestamp": datetime.now(timezone.utc).isoformat(), "temperatura_c": "INVALIDO_NAN", "umidade_pct": None}
    return evs + [dup, inv]

if __name__ == "__main__":
    for ev in construir_lote():
        print(json.dumps(ev))
