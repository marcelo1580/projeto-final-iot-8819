import json
from pathlib import Path
from simulador_iot import construir_lote

ESTADO = Path("estado_iot_8819.json")
DLQ = Path("dlq_8819.jsonl")
RESUMO = Path("resumo_iot_8819.json")

def validar(ev):
    if not isinstance(ev, dict): return False, "payload_nao_dict"
    if not isinstance(ev.get("event_id"), str) or not ev.get("event_id"): return False, "event_id_ausente"
    if ev.get("device_id") != "sensor-8819": return False, "device_id_invalido"
    t = ev.get("temperatura_c")
    if not isinstance(t, (int, float)) or isinstance(t, bool): return False, "temperatura_invalida"
    return True, "ok"

def rodar():
    st = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {
        "aluno_id": "aluno-8819", "device_id": "sensor-8819", "ids": [],
        "total_validos_processados": 0, "duplicatas_ignoradas": 0,
        "invalidos_dlq": 0, "alertas_temperatura_alta": 0, "ultima_temperatura_c": None,
    }
    vistos = set(st["ids"])
    for i, ev in enumerate(construir_lote(), 1):
        print(f"[INGESTAO] seq={i} payload={json.dumps(ev)}")
        ok, motivo = validar(ev)
        if not ok:
            st["invalidos_dlq"] += 1
            with DLQ.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"motivo": motivo, "evento": ev}) + "\n")
            print(f"[DLQ] isolado event_id={ev.get('event_id')} motivo={motivo}")
            continue
        eid = ev["event_id"]
        if eid in vistos:
            st["duplicatas_ignoradas"] += 1
            print(f"[IDEMPOTENCIA] duplicado_ignorado event_id={eid} (contagem_inalterada={st['total_validos_processados']})")
            continue
        vistos.add(eid); st["ids"].append(eid); st["total_validos_processados"] += 1
        t = float(ev["temperatura_c"]); st["ultima_temperatura_c"] = t
        if t > 38.0: st["alertas_temperatura_alta"] += 1
        print(f"[PROCESSADO] ACK event_id={eid} temp={t} total={st['total_validos_processados']}")
    ESTADO.write_text(json.dumps(st, indent=2), encoding="utf-8")
    res = {k: st[k] for k in ["aluno_id","device_id","total_validos_processados","duplicatas_ignoradas","invalidos_dlq","alertas_temperatura_alta","ultima_temperatura_c"]}
    RESUMO.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("[RESUMO]", json.dumps(res))

if __name__ == "__main__":
    rodar()
