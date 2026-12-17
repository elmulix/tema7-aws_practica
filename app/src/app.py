"""API mínima del Tema 7: responde con datos del despliegue."""
import json
import os
from datetime import datetime, timezone


def handler(event, context):
    cuerpo = {
        "mensaje": "Hola desde AWS Lambda (Tema 7, UNIR)",
        "version": os.environ.get("VERSION", "local"),
        "region": os.environ.get("AWS_REGION", "local"),
        "arquitectura": "arm64 (Graviton)",
        "hora_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json; charset=utf-8"},
        "body": json.dumps(cuerpo, ensure_ascii=False),
    }
