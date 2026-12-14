# E3 · Evidencias de ejecución

Ejecutado en Windows con Python 3.12.10 usando el entorno virtual del laboratorio con las herramientas oficiales del caso práctico: `pytest 9.2.0`, `pytest-cov 7.1.0`, `ruff 0.17.7`, `bandit 1.9.4` y `radon 6.0.1`.

| Salida | Qué registra |
| --- | --- |
| [01-borrador-spec.txt](01-borrador-spec.txt) | `MODULO=borrador_ia.reembolso_v0 python -m pytest -q --tb=no tests`. 8 fallan y 7 pasan. |
| [02-borrador-tests-ia.txt](02-borrador-tests-ia.txt) | `python -m pytest -v --no-header tests_ia`. Las 3 pruebas incluidas en el PR del borrador pasan. |
| [03-ciclo-tdd.txt](03-ciclo-tdd.txt) | Comprobación intermedia de los 8 casos de porcentajes durante el ciclo TDD. |
| [04-version-spec.txt](04-version-spec.txt) | `python -m pytest -v --no-header tests`. Los 15 casos de la especificación pasan en `rutacolca.reembolso`. |
| [05-compuertas-borrador.txt](05-compuertas-borrador.txt) | `python calidad/verificar.py borrador_ia.reembolso_v0`. **2/7 compuertas** (cobertura 94 %, complejidad máxima 6; fallan pruebas, Ruff `S602`, Bandit `B602`, dependencias `reembolsos_peru` y política). |
| [06-compuertas-version.txt](06-compuertas-version.txt) | `python calidad/verificar.py rutacolca.reembolso`. **7/7 compuertas** (15/15 pruebas, cobertura 91 %, sin avisos de Ruff, sin hallazgos medios/altos de Bandit, complejidad máxima 4, dependencias aprobadas y uso de `politica.LIMITE_AGENTE`). |
| [07-bordes-adicionales.txt](07-bordes-adicionales.txt) | 20 comprobaciones complementarias: precisión decimal, S/ 300.005, monto máximo, valores no finitos, reutilización efectiva de política y firma. |

## Comandos para reproducir

Desde la raíz del proyecto con las dependencias aprobadas instaladas:

```powershell
$env:MODULO = 'borrador_ia.reembolso_v0'
python -m pytest -q --tb=no tests
Remove-Item Env:MODULO
python -m pytest -v --no-header tests_ia
python calidad/verificar.py borrador_ia.reembolso_v0

python -m pytest -v --no-header tests
python calidad/verificar.py rutacolca.reembolso
```

El script auxiliar [reproducir-casos.py](reproducir-casos.py) se conserva como respaldo ejecutable sin dependencias externas.
