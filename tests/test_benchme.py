"""Pruebas del validador y el instalador. No usan IA: corren los scripts en carpetas temporales.

    python3 -m unittest discover tests
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAPTURA = "f-01-marca-precios-2026-01-15.png"
REGISTRO = f"""| ID | Tipo | Respaldo |
| :-- | :-- | :-- |
| `[F-01]` | Web | `capturas/{CAPTURA}` |
| `[F-02]` | Web | Sin captura: bloqueo 403 |
| `[F-04]` | Paper | Sin captura: es un PDF |

| ID | Segmento |
| :-- | :-- |
| `[E-01]` | Cliente nuevo |

| ID | Qué se observó | Fuente |
| :-- | :-- | :-- |
| `INC-01` | Enlace roto | `[F-01]` |
"""
FICHA = "Cuesta S/ 49 `[F-01]` y tarda `[F-01]` a 20 minutos `[F-02]`. Lo confirma `[E-01]` `[F-04]`. Falla `INC-01`.\n"


def correr(script, *args, home=None):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    if home:
        env["HOME"] = str(home)
    r = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr


class ConCarpeta(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name).resolve()


class Validador(ConCarpeta):
    def validar(self, ficha=FICHA, registro=REGISTRO, captura=True, **otros):
        archivos = {"estado_benchmark.md": "# Estado\n", "02_fichas/a.md": ficha,
                    "03_fuentes/registro_de_fuentes.md": registro, **otros}
        if captura:
            archivos[f"03_fuentes/capturas/{CAPTURA}"] = "x"
        for ruta, texto in archivos.items():
            p = self.dir / ruta
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(texto, encoding="utf-8")
        return correr(RAIZ / "scripts/validar_benchme.py", self.dir)

    def test_proyecto_correcto_pasa_sin_avisos(self):
        codigo, salida = self.validar()
        self.assertEqual(codigo, 0, salida)
        self.assertIn("sin errores ni avisos", salida)

    def test_cita_dentro_de_un_rango(self):
        for rango in ("`[F-01]`–`[F-04]`", "F-01 a F-04", "F-01–04"):
            codigo, salida = self.validar(FICHA + rango)
            self.assertEqual(codigo, 1, rango)
            self.assertIn("F-03", salida)

    def test_codigo_repetido(self):
        codigo, salida = self.validar(registro=REGISTRO + "\n| `[F-02]` | Otra web |  |\n")
        self.assertEqual(codigo, 1)
        self.assertIn("repetidos en el registro, cada uno debe nombrar una sola cosa: F-02", salida)

    def test_inconsistencias(self):
        codigo, salida = self.validar(FICHA + "`INC-07`")
        self.assertEqual(codigo, 1)
        self.assertIn("no están en el registro: INC-07", salida)
        codigo, salida = self.validar(registro=REGISTRO + "| `INC-01` | Otra falla | `[F-99]` |\n")
        self.assertEqual(codigo, 1)
        self.assertIn("una sola cosa: INC-01", salida)
        self.assertIn("su propia fila: F-99", salida)

    def test_entrevista_fuera_de_la_muestra(self):
        codigo, salida = self.validar(FICHA + "`[E-07]`")
        self.assertEqual(codigo, 1)
        self.assertIn("E-07", salida)

    def test_codigo_mal_escrito(self):
        codigo, salida = self.validar(FICHA + "`[F-9]`")
        self.assertEqual(codigo, 1)
        self.assertIn("mal escritos", salida)

    def test_captura_que_no_existe(self):
        codigo, salida = self.validar(captura=False)
        self.assertEqual(codigo, 1)
        self.assertIn(CAPTURA, salida)

    def test_cifras_sin_fuente_y_marcadores(self):
        informe = ("# Informe\n\nEl 87% abandona.\n\n- 3 de cada 10 vuelven, propuesta de la IA\n"
                   "- TODO el equipo coincide\n- TODO: cerrar\n\n| x | 40% | `[F-01]` |\n| y | 55% | |\n")
        codigo, salida = self.validar(**{"04_entregables/informe.md": informe})
        self.assertEqual(codigo, 0, salida)
        self.assertIn("87%", salida)
        self.assertIn("55%", salida)
        self.assertIn("TODO: cerrar", salida)
        for bien in ("40%", "3 de cada 10", "coincide"):
            self.assertNotIn(bien, salida)

    def test_fuente_citada_solo_en_el_estado_no_cuenta(self):
        _, salida = self.validar(FICHA.replace(" `[F-04]`", ""), **{"estado_benchmark.md": "Va en F-04 · P-00\n"})
        self.assertIn("sin citar en otros archivos: F-04", salida)
        self.assertNotIn("P-00", salida)

    def test_versiones_anteriores_no_se_revisan(self):
        codigo, salida = self.validar(**{"04_entregables/.versiones/informe-2026-01-15.md": "`[F-99]`"})
        self.assertEqual(codigo, 0, salida)


class Instalador(ConCarpeta):
    def setUp(self):
        super().setUp()
        self.skill = self.dir / "benchme-main"
        (self.skill / "scripts").mkdir(parents=True)
        shutil.copy(RAIZ / "scripts/instalar.py", self.skill / "scripts")
        self.script = self.skill / "scripts/instalar.py"
        self.home = self.dir / "home"
        self.claude = self.home / ".claude/skills/benchme"

    def test_instala_y_quita_desde_el_zip(self):
        correr(self.script, home=self.home)
        for base in (".claude/skills", ".agents/skills", ".gemini/config/skills"):
            self.assertEqual((self.home / base / "benchme").resolve(), self.skill)
        correr(self.script, "--quitar", home=self.home)
        self.assertFalse(self.claude.is_symlink())

    def test_respeta_un_enlace_ajeno(self):
        ajena = self.dir / "otra"
        ajena.mkdir()
        self.claude.parent.mkdir(parents=True)
        self.claude.symlink_to(ajena)
        for args in ((), ("--quitar",)):
            correr(self.script, *args, home=self.home)
            self.assertEqual(self.claude.resolve(), ajena)


class Documentos(unittest.TestCase):
    def test_referencias_enlazadas_y_existentes(self):
        skill = (RAIZ / "SKILL.md").read_text(encoding="utf-8")
        citadas = set(re.findall(r"references/([\w-]+\.md)", skill))
        self.assertEqual(citadas, {p.name for p in (RAIZ / "references").glob("*.md")})


if __name__ == "__main__":
    unittest.main()
