"""Compuertas del AG-15. Uso: python calidad/verificar.py rutacolca.reembolso."""

import ast
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

RAIZ = Path(__file__).resolve().parents[1]
APROBADAS = {
    linea.strip()
    for linea in (RAIZ / "calidad/dependencias_aprobadas.txt").read_text(encoding="utf-8").splitlines()
    if linea.strip() and not linea.lstrip().startswith("#")
}


def correr(comando, **opciones):
    return subprocess.run(
        comando, cwd=RAIZ, capture_output=True, encoding="utf-8", errors="replace", **opciones
    )


def salida_json(comando, codigos_validos):
    try:
        resultado = correr(comando)
        if resultado.returncode not in codigos_validos:
            detalle = resultado.stderr.strip() or resultado.stdout.strip()
            raise ValueError(detalle or f"código de salida {resultado.returncode}")
        return json.loads(resultado.stdout)
    except (OSError, ValueError) as error:
        raise ValueError(f"{comando[0]}: {error}") from error


def pruebas_y_cobertura(modulo):
    entorno = {**os.environ, "MODULO": modulo, "PYTHONIOENCODING": "utf-8"}
    with TemporaryDirectory(prefix="ag15-") as temporal:
        reporte = Path(temporal) / "cobertura.json"
        entorno["COVERAGE_FILE"] = str(Path(temporal) / ".coverage")
        resultado = correr(
            [
                sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests",
                f"--cov={modulo}", f"--cov-report=json:{reporte}",
            ],
            env=entorno,
        )
        salida = (resultado.stdout.strip() or resultado.stderr.strip()).splitlines()
        resumen = salida[-1] if salida else f"pytest: código de salida {resultado.returncode}"
        if not reporte.is_file():
            return resultado.returncode == 0, resumen, None
        cobertura = json.loads(reporte.read_text(encoding="utf-8"))["totals"]["percent_covered"]
        return resultado.returncode == 0, resumen, cobertura


def estilo(archivo):
    avisos = salida_json(
        ["ruff", "check", "--select", "E,F,B,S", "--output-format", "json", str(archivo)],
        (0, 1),
    )
    codigos = sorted({aviso["code"] for aviso in avisos})
    return not codigos, ", ".join(codigos) or "sin avisos"


def seguridad(archivo):
    informe = salida_json(["bandit", "-q", "-f", "json", str(archivo)], (0, 1))
    if informe["errors"]:
        raise ValueError("Bandit reportó errores de análisis.")
    altos = sorted({
        hallazgo["test_id"]
        for hallazgo in informe["results"]
        if hallazgo["issue_severity"] in {"MEDIUM", "HIGH"}
    })
    return not altos, ", ".join(altos) or "sin hallazgos medios o altos"


def complejidad(archivo):
    informe = salida_json(["radon", "cc", "-j", str(archivo)], (0,))
    bloques = informe[str(archivo)]
    if not isinstance(bloques, list):
        raise ValueError("Radon reportó un error de análisis.")
    maxima = max((bloque["complexity"] for bloque in bloques), default=0)
    return maxima <= 10, f"máxima {maxima}"


def dependencias(codigo):
    imports = set()
    for nodo in ast.walk(ast.parse(codigo)):
        if isinstance(nodo, ast.Import):
            imports.update(alias.name.partition(".")[0] for alias in nodo.names)
        elif isinstance(nodo, ast.ImportFrom) and nodo.level == 0:
            imports.add(nodo.module.partition(".")[0])
    ajenas = sorted(imports - sys.stdlib_module_names - APROBADAS - {"rutacolca"})
    return not ajenas, ", ".join(ajenas) or "solo stdlib, aprobadas o internas"


def main(modulo):
    archivo = RAIZ / (modulo.replace(".", "/") + ".py")
    if not archivo.is_file():
        print(f"Módulo inexistente: {archivo}", file=sys.stderr)
        return 1
    codigo = archivo.read_text(encoding="utf-8")
    resultados = []

    def compuerta(nombre, aprobada, detalle):
        resultados.append(aprobada)
        print(f"{'PASA ' if aprobada else 'FALLA'} {nombre:<27} {detalle}")

    aprobada, resumen, cobertura = pruebas_y_cobertura(modulo)
    compuerta("1. Pruebas de la spec", aprobada, resumen)
    detalle = f"{cobertura:.0f} %" if cobertura is not None else "sin reporte de pytest-cov"
    compuerta("2. Cobertura >= 90 %", cobertura is not None and cobertura >= 90, detalle)
    for nombre, comprobar in (
        ("3. Estilo y errores", estilo),
        ("4. Seguridad (bandit)", seguridad),
        ("5. Complejidad <= 10", complejidad),
        ("6. Dependencias aprobadas", lambda _: dependencias(codigo)),
    ):
        try:
            aprobada, detalle = comprobar(archivo)
        except (ValueError, KeyError, TypeError, SyntaxError) as error:
            aprobada, detalle = False, f"verificación incompleta ({error})"
        compuerta(nombre, aprobada, detalle)

    usa_politica = "LIMITE_AGENTE" in codigo and not re.search(r"\b(300|500)\b", codigo)
    detalle = "usa politica.LIMITE_AGENTE" if usa_politica else "límite escrito a mano"
    compuerta("7. Regla de la política", usa_politica, detalle)
    print(f"\nResultado: {sum(resultados)}/{len(resultados)} compuertas")
    return int(not all(resultados))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "rutacolca.reembolso"))
