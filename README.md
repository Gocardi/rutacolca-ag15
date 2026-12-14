# RutaColca · Laboratorio AG-15

Trabajo grupal de Construcción de Software, EPIS-UNSA, 2026-B. La historia **HU-RC-21** calcula el reembolso por cancelación de una reserva y determina si corresponde derivarlo a un supervisor.

**Repositorio:** https://github.com/Gocardi/rutacolca-ag15  
**PR del borrador de IA (Solicitar cambios):** https://github.com/Gocardi/rutacolca-ag15/pull/2  
**PR de la implementación del equipo (7/7 compuertas):** https://github.com/Gocardi/rutacolca-ag15/pull/1

| Entregable | Archivo |
| --- | --- |
| E1 · Especificación con seis escenarios | [spec.md](specs/hu-rc-21/spec.md) |
| E2 · Hoja de revisión, decisión y socialización | [revision-pr.md](docs/ia/ag15/revision-pr.md) |
| E3 · Implementación y evidencias (15/15 y 7/7) | [reembolso.py](rutacolca/reembolso.py), [evidencias](docs/ia/ag15/evidencias/) |
| E4 · Instrucciones para el asistente | [AGENTS.md](AGENTS.md) |
| E5 · Bitácora | [bitacora-ia.md](docs/ia/ag15/bitacora-ia.md) |
| Propuesta de PR | [propuesta-pr.md](docs/ia/ag15/propuesta-pr.md) |

## Reproducir en PowerShell

Desde esta carpeta, con Python 3.12 y las dependencias aprobadas:

```powershell
python -m venv .venv
$env:Path = "$(Resolve-Path .venv/Scripts);$env:Path"
python -m pip install pytest pytest-cov ruff bandit radon

$env:MODULO = 'borrador_ia.reembolso_v0'
python -m pytest -q tests
Remove-Item Env:MODULO
python -m pytest -q tests_ia
python calidad/verificar.py borrador_ia.reembolso_v0

python -m pytest -q tests
python calidad/verificar.py rutacolca.reembolso
```

Para Bash, usar `source .venv/bin/activate` y `MODULO=borrador_ia.reembolso_v0 python -m pytest -q tests`.

## Evidencia verificada

- **Borrador de la IA (`borrador_ia.reembolso_v0`):** `8 failed, 7 passed` en `tests/`, `3 passed` en `tests_ia/` y **2/7 compuertas** en `calidad/verificar.py` (cobertura 94 %, complejidad máxima 6; fallan pruebas, Ruff `S602`, Bandit `B602`, dependencia no aprobada `reembolsos_peru` y límite escrito a mano).
- **Implementación del equipo (`rutacolca.reembolso`):** **15/15 pruebas** en `tests/`, **7/7 compuertas** en `calidad/verificar.py` (cobertura 91 %, sin avisos en Ruff, sin hallazgos medios o altos en Bandit, complejidad máxima 4, dependencias aprobadas y uso de `politica.LIMITE_AGENTE`) y 20 comprobaciones adicionales de bordes.
- Todas las salidas oficiales están registradas en [docs/ia/ag15/evidencias/](docs/ia/ag15/evidencias/README.md).

## Ejemplo de uso

```python
from rutacolca.reembolso import calcular_reembolso

resultado = calcular_reembolso("120.25", 30, "cliente")
assert str(resultado["monto"]) == "60.13"
assert resultado["porcentaje"] == 50
assert resultado["requiere_supervisor"] is False
```
