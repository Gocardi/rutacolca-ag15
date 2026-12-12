# E3 · Evidencias de ejecución

Ejecutado en Windows con Python 3.12.10. El acceso de terminal a PyPI falló y el intento posterior de descarga por navegador fue rechazado. Las pruebas de la especificación y del PR se corrieron con un ejecutor auxiliar limitado a las dos construcciones usadas por las pruebas entregadas (`parametrize` y `raises`). La ejecución oficial de pytest y la medición de cobertura quedan pendientes.

| Salida | Qué registra |
| --- | --- |
| [01-borrador-spec.txt](01-borrador-spec.txt) | Ejecución auxiliar de los 15 casos originales sobre el borrador. 8 fallan y 7 pasan. |
| [02-borrador-tests-ia.txt](02-borrador-tests-ia.txt) | Ejecución auxiliar de las tres aserciones del PR. Las tres pasan. |
| [03-ciclo-tdd.txt](03-ciclo-tdd.txt) | Comprobación intermedia de ocho casos de porcentajes antes de terminar la función pública. |
| [04-version-spec.txt](04-version-spec.txt) | Ejecución auxiliar de los 15 casos originales sobre la implementación. Los 15 pasan. |
| [05-compuertas-borrador.txt](05-compuertas-borrador.txt) | Salida del verificador sobre el borrador. Radon pasa, las compuertas 6 y 7 fallan por defectos reales y faltan herramientas para las compuertas 1–4. |
| [06-compuertas-version.txt](06-compuertas-version.txt) | Salida del verificador sobre la implementación. Pasan 5–7. Las compuertas 1–4 quedan incompletas. |
| [07-bordes-adicionales.txt](07-bordes-adicionales.txt) | Bordes adicionales, manejo de precisión, reutilización de política y firma. |

Desde la raíz del proyecto, este auxiliar reproduce las salidas 01, 02 y 04:

```powershell
python docs/ia/ag15/evidencias/reproducir-casos.py tests/test_reembolso.py borrador_ia.reembolso_v0
python docs/ia/ag15/evidencias/reproducir-casos.py tests_ia/test_reembolso_ia.py borrador_ia.reembolso_v0
python docs/ia/ag15/evidencias/reproducir-casos.py tests/test_reembolso.py rutacolca.reembolso
```

Para ejecutar las compuertas oficiales, seguir los comandos del [README del proyecto](../../../../README.md). El dato de 94 % de cobertura del borrador procede de la página 7 de la consigna.
