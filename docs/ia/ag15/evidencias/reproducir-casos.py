from contextlib import contextmanager
from pathlib import Path
import os
import runpy
import sys
from types import SimpleNamespace

def parametrize(names, values):
    def decorate(function):
        function.arguments = values
        return function
    return decorate

@contextmanager
def raises(expected):
    try:
        yield
    except expected:
        return
    raise AssertionError(f"DID NOT RAISE {expected.__name__}")

sys.path.insert(0, str(Path.cwd()))
sys.modules["pytest"] = SimpleNamespace(
    mark=SimpleNamespace(parametrize=parametrize), raises=raises
)
tests = sys.argv[1]
os.environ["MODULO"] = sys.argv[2]
namespace = runpy.run_path(tests)
passed = failed = 0
print(f"Ejecucion auxiliar (stdlib) | {tests} | MODULO={sys.argv[2]}")
for name, function in namespace.items():
    if not name.startswith("test_"):
        continue
    for args in getattr(function, "arguments", [()]):
        if not isinstance(args, tuple):
            args = (args,)
        try:
            function(*args)
        except Exception as error:
            failed += 1
            print(f"FALLA {name}{args}: {type(error).__name__}: {error}".rstrip())
        else:
            passed += 1
            print(f"PASA  {name}{args}")
print(f"Total: {passed} passed, {failed} failed")
sys.exit(bool(failed))
