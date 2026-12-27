# Projeto Final Integrador — Arquitetura Completa em Nuvem (aluno-8819)

- **Data UTC:** 2026-12-27 22:37:00 UTC
- **Identificadores:** `aluno-8819` | `sensor-8819`
- **Projeto GCP:** `case-99-d1677` (`462655052173`)
- **Fluxo ponta a ponta:** `simulador_iot.py` -> `pipeline_iot.py` (validacao, idempotencia e DLQ `dlq_8819.jsonl`) -> `resumo_iot_8819.json` -> `app.py` (`/health`, `/iot/resumo`, `/iot/analise`)
- **Containerizacao:** `Dockerfile` (`python:3.11-slim`, usuario `appuser`, porta `8080`) e `.dockerignore`
- **Destino planejado:** `us-central1-docker.pkg.dev/case-99-d1677/repo-8819/minha-app-cloud:8819-v2` no Cloud Run (`api-8819`)
- **Status de publicacao externa:** bloqueado por `UREQ_PROJECT_BILLING_NOT_FOUND` (conta de avaliacao `01480F-C270F0-EE94B8` com `OPEN: False`)
