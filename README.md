# Práctica Tema 7 · Despliegue seguro en AWS con GitHub Actions

**Asignatura:** Cloud Computing, DevOps y DevOps Culture (UNIR) · **Tema 7:** Amazon Web Services

API serverless (AWS Lambda arm64 + API Gateway HTTP) desplegada con AWS SAM desde GitHub Actions:

- **Sin llaves de acceso:** credenciales temporales vía OIDC.
- **Mínimo privilegio:** el rol solo puede usarlo tu repositorio, desde el ambiente `tema7`, y solo sobre recursos `tema7-*`.
- **FinOps:** etiquetas de costo (`curso`, `tema`, `alumno`) y presupuesto de USD 5 con alertas.

```
Pull request ──► calidad (pytest + cfn-lint)
merge a main ──► desplegar ──OIDC──► rol tema7-github-deploy ──► sam deploy ──► API Gateway → Lambda
Run workflow (eliminar) ──► borra la pila
```

## Estructura

| Ruta | Contenido |
|---|---|
| `aws/tema7-guardrails.yaml` | Presupuesto, proveedor OIDC, rol `tema7-github-deploy` y bucket de artefactos (una vez por cuenta) |
| `app/template.yaml` | Plantilla SAM de la API |
| `app/src/`, `app/tests/` | Código y pruebas (`pytest`) |
| `.github/workflows/tema7.yml` | Pipeline: `calidad` → `desplegar` (ambiente `tema7`) y `eliminar` manual |

## Inicio rápido

1. Haz **fork** de este repositorio.
2. En **tu propia cuenta de AWS** (nunca en una cuenta compartida), crea la pila `tema7-guardrails` en CloudFormation con `aws/tema7-guardrails.yaml`.
3. En tu fork, crea las variables de repositorio (Settings → Secrets and variables → Actions → Variables): `AWS_ROLE_ARN`, `ARTIFACTS_BUCKET` y `AWS_REGION`, con las salidas de la pila.
4. Abre un pull request con un cambio en `app/src/app.py`, fusiónalo y revisa la ejecución de `tema7-api`.
5. **Limpieza:** Actions → `tema7-api` → Run workflow → `eliminar`; vacía el bucket de artefactos y elimina la pila `tema7-guardrails`.

La guía completa, con entregables y rúbrica, está publicada en el aula virtual. Dudas: en el foro del curso.
