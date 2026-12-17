# SPDX-License-Identifier: GPL-2.0-only
"""Integração do cancelamento seguro no gow3_build.py, sem o jogo: um ps3recomp falso (carregador e tradutor lentos,
que iniciam um processo neto) e um projeto CMake mínimo cujo "exe" sai de um comando lento.

Cobre: cancelamento durante a geração (traduzir) e durante a compilação, falha de etapa, a saída anterior intacta
nos três casos, o neto encerrado junto, o registro em logs/execucoes.jsonl e a retomada (--retomar) só com entradas
e saídas iguais.

    python native/game/tests/test_gow3_build_cancel.py            (usa o gow3_build.py ao lado)
    GOW3_BUILD=<outro gow3_build.py> python ...                   (testa outra cópia)
Precisa de cmake e ninja no PATH para os testes da compilação (senão eles são pulados e aparecem como pulados).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from pathlib import Path

BUILD = Path(os.environ.get("GOW3_BUILD") or Path(__file__).resolve().parents[1] / "gow3_build.py")
sys.path.insert(0, str(BUILD.parent))
import gow3_build_seguro as S  # noqa: E402

# Neto: grava o próprio PID em $FAKE_NETO e dorme (herda o ambiente do processo que o inicia).
NETO = ("import subprocess,sys; subprocess.Popen([sys.executable,'-c',"
        "\"import os,time; open(os.environ['FAKE_NETO'],'w').write(str(os.getpid())); time.sleep(120)\"])")

LOADER = textwrap.dedent("""
    import json, os, sys, time
    elf, out = sys.argv[1], sys.argv[sys.argv.index('-o') + 1]
    if os.environ.get('FAKE_FAIL') == 'carregar': print('erro de propósito'); sys.exit(2)
    stem = os.path.splitext(os.path.basename(elf))[0]
    for k in ('functions', 'imports', 'image', 'loader'):
        json.dump([] if k != 'loader' else {}, open(os.path.join(out, f'{stem}.{k}.json'), 'w'))
""")

LIFTER = textwrap.dedent("""
    import os, sys, time
    out = sys.argv[sys.argv.index('-o') + 1]
    tag = os.environ.get('FAKE_TAG', 'v1')
    if os.environ.get('FAKE_NETO'): exec(%r)
    for i in range(4):
        open(os.path.join(out, f'ppu_recomp_{i:03d}.cpp'), 'w').write(f'// {tag} {i}\\n')
        time.sleep(float(os.environ.get('FAKE_SLEEP', '0')))
    if os.environ.get('FAKE_FAIL') == 'traduzir': print('erro de propósito'); sys.exit(3)
    print('4 functions lifted')
""") % NETO

LENTO = textwrap.dedent("""
    import os, sys, time
    if os.environ.get('FAKE_NETO'): exec(%r)
    time.sleep(float(os.environ.get('FAKE_SLEEP', '0')))
    if os.environ.get('FAKE_FAIL') == 'compilar': print('error: falha de propósito'); sys.exit(1)
    open(sys.argv[1], 'w').write(open(sys.argv[2]).read())
""") % NETO


def jsonl(w: Path):
    return [json.loads(l) for l in (w / "logs" / "execucoes.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.ps3r = self.root / "ps3recomp"
        (self.ps3r / "tools").mkdir(parents=True)
        (self.ps3r / "tools" / "ppu_loader.py").write_text(LOADER, encoding="utf-8")
        (self.ps3r / "tools" / "ppu_lifter.py").write_text(LIFTER, encoding="utf-8")
        self.w = self.root / "trabalho"
        self.elf = self.root / "jogo.elf"
        self.elf.write_bytes(b"\x7fELF" + b"\0" * 60)

    def tearDown(self):
        for _ in range(5):
            try:
                self.tmp.cleanup()
                return
            except OSError:
                time.sleep(1)

    def gb(self, passos, *extra, env=None, cancelar_quando=None):
        e = dict(os.environ, **(env or {}))
        cmd = [sys.executable, str(BUILD), "--elf", str(self.elf), "--ps3recomp", str(self.ps3r), "--trabalho",
               str(self.w), "--passos", passos, *extra]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=e, text=True, errors="replace")
        if cancelar_quando:
            def vigia():
                t = time.time()
                while time.time() - t < 60 and p.poll() is None:
                    if cancelar_quando():
                        (self.w / S.CANCELAR).write_text("")
                        return
                    time.sleep(0.1)
            threading.Thread(target=vigia, daemon=True).start()
        out, _ = p.communicate(timeout=300)
        return p.returncode, out


class TestGeracao(Base):
    def test_normal_cancelamento_falha_e_retomada(self):
        rc, out = self.gb("elf,carregar,traduzir")
        self.assertEqual(rc, 0, out)
        rec = self.w / "recompiled"
        self.assertEqual((rec / "ppu_recomp_000.cpp").read_text(), "// v1 0\n")
        antes = {p.name: p.read_bytes() for p in rec.iterdir()}

        # cancelamento durante a geração: o tradutor (v2, lento, com neto) é parado no meio
        neto = self.root / "neto_traduzir.pid"
        rc, out = self.gb("traduzir", env={"FAKE_TAG": "v2", "FAKE_SLEEP": "2", "FAKE_NETO": str(neto)},
                          cancelar_quando=lambda: (self.w / "recompiled.novo" / "ppu_recomp_000.cpp").exists())
        self.assertEqual(rc, 1, out)
        self.assertIn("CANCELADO em traduzir", out)
        self.assertEqual({p.name: p.read_bytes() for p in rec.iterdir()}, antes, "a tradução publicada mudou")
        time.sleep(0.5)
        self.assertFalse(S._pid_vivo(int(neto.read_text())), "o neto do tradutor continuou vivo")
        fim = [d for d in jsonl(self.w) if d["fase"] == "fim"][-1]
        self.assertEqual((fim["etapa"], fim["resultado"]), ("traduzir", "cancelado"))
        self.assertIn("pedido de cancelamento", fim["motivo"])
        self.assertTrue(fim["entradas"])

        # falha de etapa: a tradução publicada continua a v1; a .novo da falha é descartada na próxima execução
        rc, out = self.gb("traduzir", env={"FAKE_TAG": "v3", "FAKE_FAIL": "traduzir"})
        self.assertEqual(rc, 1, out)
        self.assertIn("FALHOU em traduzir", out)
        self.assertEqual({p.name: p.read_bytes() for p in rec.iterdir()}, antes)
        self.assertEqual([d for d in jsonl(self.w) if d["fase"] == "fim"][-1]["resultado"], "falhou")

        # retomada: entradas iguais e saídas intactas -> pula; o CANCELAR antigo não vale para a nova execução
        (self.w / S.CANCELAR).write_text("")
        rc, out = self.gb("carregar,traduzir", "--retomar")
        self.assertEqual(rc, 0, out)
        self.assertIn("CANCELAR antigo removido", out)
        self.assertIn("carregar: retomado", out)
        self.assertIn("traduzir: retomado", out)
        self.assertFalse((self.w / "recompiled.novo").exists())

        # saída adulterada -> não retoma, gera de novo
        (rec / "ppu_recomp_001.cpp").write_text("// mexido\n")
        rc, out = self.gb("traduzir", "--retomar")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("traduzir: retomado", out)
        self.assertEqual((rec / "ppu_recomp_001.cpp").read_text(), "// v1 1\n")

        # entrada diferente (outro ELF) -> não retoma
        self.elf.write_bytes(b"\x7fELF" + b"\1" * 60)
        rc, out = self.gb("elf,carregar,traduzir", "--retomar")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("carregar: retomado", out)
        self.assertNotIn("traduzir: retomado", out)

    def test_falha_no_carregar_preserva_analise(self):
        rc, out = self.gb("elf,carregar")
        self.assertEqual(rc, 0, out)
        antes = sorted(p.name for p in (self.w / "analise").iterdir())
        rc, out = self.gb("carregar", env={"FAKE_FAIL": "carregar"})
        self.assertEqual(rc, 1, out)
        self.assertEqual(sorted(p.name for p in (self.w / "analise").iterdir()), antes)

    def test_trava_recusa_segunda_execucao(self):
        self.w.mkdir(parents=True)
        vivo = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        try:
            (self.w / S.TRAVA).write_text(json.dumps({"pid": vivo.pid, "inicio": "teste"}))
            rc, out = self.gb("elf")
            self.assertEqual(rc, 3, out)
            self.assertIn("outra execução do gow3_build", out)
        finally:
            vivo.kill(); vivo.wait()


@unittest.skipUnless(shutil.which("cmake") and shutil.which("ninja"), "cmake/ninja fora do PATH")
class TestCompilacao(Base):
    def setUp(self):
        super().setUp()
        proj = self.root / "proj"
        proj.mkdir()
        (proj / "lento.py").write_text(LENTO, encoding="utf-8")
        (proj / "fonte.txt").write_text("v1")
        py = Path(sys.executable).as_posix()
        (proj / "CMakeLists.txt").write_text(textwrap.dedent(f"""
            cmake_minimum_required(VERSION 3.20)
            project(falso NONE)
            add_custom_command(OUTPUT ${{CMAKE_BINARY_DIR}}/GOW3Native.exe
              COMMAND "{py}" "{(proj / 'lento.py').as_posix()}" ${{CMAKE_BINARY_DIR}}/GOW3Native.exe "{(proj / 'fonte.txt').as_posix()}"
              DEPENDS "{(proj / 'fonte.txt').as_posix()}")
            add_custom_target(exe ALL DEPENDS ${{CMAKE_BINARY_DIR}}/GOW3Native.exe)
        """), encoding="utf-8")
        self.proj = proj
        b = self.w / "build"
        subprocess.run(["cmake", "-S", str(proj), "-B", str(b), "-G", "Ninja"], check=True, capture_output=True)
        rc, out = self.gb("elf")
        self.assertEqual(rc, 0, out)
        st = json.loads((self.w / "estado.json").read_text(encoding="utf-8"))
        st["build_dir"] = str(b)
        (self.w / "estado.json").write_text(json.dumps(st), encoding="utf-8")

    def test_cancelamento_e_falha_na_compilacao(self):
        rc, out = self.gb("compilar")
        self.assertEqual(rc, 0, out)
        man = json.loads((self.w / "saida" / "manifesto.json").read_text(encoding="utf-8"))
        self.assertEqual((self.w / "saida" / "GOW3Native.exe").read_text(), "v1")
        self.assertEqual(json.loads((self.w / "estado.json").read_text(encoding="utf-8"))["exe_sha256"], man["sha256"])

        # cancelamento no meio da compilação (v2 lenta, com neto): saida/ continua a v1; o estado não aponta exe
        neto = self.root / "neto_compilar.pid"
        (self.proj / "fonte.txt").write_text("v2")
        rc, out = self.gb("compilar", env={"FAKE_SLEEP": "30", "FAKE_NETO": str(neto)},
                          cancelar_quando=lambda: neto.exists() and neto.read_text().strip() != "")
        self.assertEqual(rc, 1, out)
        self.assertIn("CANCELADO em compilar", out)
        self.assertIn("nenhum executável novo foi publicado", out)
        self.assertEqual((self.w / "saida" / "GOW3Native.exe").read_text(), "v1")
        self.assertNotIn("exe", json.loads((self.w / "estado.json").read_text(encoding="utf-8")))
        time.sleep(0.5)
        self.assertFalse(S._pid_vivo(int(neto.read_text())), "o neto da compilação continuou vivo")

        # falha de etapa com o exe ANTIGO ainda em build/: nada é publicado nem apontado como resultado
        (self.proj / "fonte.txt").write_text("v3")
        rc, out = self.gb("compilar", env={"FAKE_FAIL": "compilar"})
        self.assertEqual(rc, 1, out)
        self.assertIn("FALHOU em compilar", out)
        self.assertEqual((self.w / "saida" / "GOW3Native.exe").read_text(), "v1")
        self.assertNotIn("exe", json.loads((self.w / "estado.json").read_text(encoding="utf-8")))

        # retomada: a compilação seguinte termina e publica a v3
        rc, out = self.gb("compilar")
        self.assertEqual(rc, 0, out)
        self.assertEqual((self.w / "saida" / "GOW3Native.exe").read_text(), "v3")
        fins = [d["resultado"] for d in jsonl(self.w) if d["fase"] == "fim" and d["etapa"] == "compilar"]
        self.assertEqual(fins, ["ok", "cancelado", "falhou", "ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
