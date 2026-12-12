# RutaColca · Laboratorio AG-15

Trabajo de Construcción de Software, UNSA, 2026-B. La historia HU-RC-21 calcula el reembolso por cancelación y determina si corresponde derivarlo a supervisión.

| Entregable | Archivo |
| --- | --- |
| E1 · Especificación con seis escenarios | [spec.md](specs/hu-rc-21/spec.md) |
| E2 · Hoja de revisión, decisión y socialización | [revision-pr.md](docs/ia/ag15/revision-pr.md) |
| E3 · Implementación y evidencias | [reembolso.py](rutacolca/reembolso.py), [evidencias](docs/ia/ag15/evidencias/) |
| E4 · Instrucciones para el asistente | [AGENTS.md](AGENTS.md) |
| E5 · Bitácora | [bitacora-ia.md](docs/ia/ag15/bitacora-ia.md) |
| Propuesta para abrir el PR | [propuesta-pr.md](docs/ia/ag15/propuesta-pr.md) |

## Reproducir en PowerShell

Desde esta carpeta, con Python 3.12 y acceso a las dependencias aprobadas:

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

Para Bash, usar `source .venv/bin/activate` y `MODULO=borrador_ia.reembolso_v0 python -m pytest -q tests` para dirigir la primera ejecución al borrador. El borrador solo se importa con los datos de las pruebas provistas. Las compuertas de la implementación también se ejecutan en GitHub Actions al abrir el PR.

## Evidencia obtenida

- El ejecutor auxiliar aplicó las aserciones de los archivos originales. Obtuvo 7/15 en el borrador, 3/3 en las pruebas del PR y 15/15 en la implementación.
- El verificador confirmó complejidad, dependencias y política para la implementación. Las compuertas de pytest, cobertura, Ruff y Bandit quedan pendientes en un entorno con las dependencias instaladas.
- El índice de [evidencias](docs/ia/ag15/evidencias/README.md) detalla los comandos y resultados. La rama `trabajo/ag15` contiene la entrega. La publicación requiere un remoto del grupo y su revisión.

## Ejemplo de uso

```python
from rutacolca.reembolso import calcular_reembolso

resultado = calcular_reembolso("120.25", 30, "cliente")
assert str(resultado["monto"]) == "60.13"
assert resultado["porcentaje"] == 50
assert resultado["requiere_supervisor"] is False
```
