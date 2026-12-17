# SPDX-License-Identifier: GPL-2.0-only
"""Testes do gow3_build_seguro.py (sem o jogo): cancelamento da árvore, trava, publicação e recuperação.

    python native/game/tests/test_gow3_build_seguro.py
"""
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gow3_build_seguro as S  # noqa: E402

# Pai que inicia um neto; os dois dormem. O neto grava o próprio PID: o teste confere que ele morreu junto.
ARVORE = r"""
import subprocess, sys, time
neto = subprocess.Popen([sys.executable, "-c", "import os,sys,time; open(sys.argv[1],'w').write(str(os.getpid())); time.sleep(120)", sys.argv[1]])
time.sleep(120)
"""


# Como no seg7 de 17/12: o pai sai com o pedido de parada, o neto (um compilador) ignora o pedido e continuaria vivo.
TEIMOSO = r"""
import signal, subprocess, sys, time
neto = subprocess.Popen([sys.executable, "-c", "import os,signal,sys,time; [signal.signal(s, signal.SIG_IGN) for s in (getattr(signal,'SIGBREAK',None), signal.SIGINT) if s]; open(sys.argv[1],'w').write(str(os.getpid())); time.sleep(120)", sys.argv[1]])
time.sleep(120)
"""


def espera_arquivo(p: Path, s=20):
    t = time.time()
    while time.time() - t < s:
        if p.exists() and p.read_text().strip():
            return int(p.read_text())
        time.sleep(0.1)
    raise AssertionError(f"{p} não apareceu")


class TestArvore(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.w = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _roda(self, **kw):
        pidf = self.w / "neto.pid"
        with open(self.w / "log.txt", "w") as log:
            S.roda_arvore([sys.executable, "-c", ARVORE, pidf], log, trabalho=self.w, **kw)

    def test_cancelar_encerra_o_neto(self):
        pidf = self.w / "neto.pid"
        def cria():
            espera_arquivo(pidf)
            (self.w / S.CANCELAR).write_text("")
        threading.Thread(target=cria, daemon=True).start()
        t0 = time.time()
        with self.assertRaises(S.Cancelado) as c:
            self._roda()
        self.assertIn("pedido de cancelamento", str(c.exception))
        neto = int(pidf.read_text())
        time.sleep(0.5)
        self.assertFalse(S._pid_vivo(neto), "o neto continuou vivo")
        self.assertLess(time.time() - t0, 60)

    def test_neto_que_ignora_o_pedido_morre_junto(self):
        pidf = self.w / "neto.pid"
        def cria():
            espera_arquivo(pidf)
            (self.w / S.CANCELAR).write_text("")
        threading.Thread(target=cria, daemon=True).start()
        with open(self.w / "log.txt", "w") as log:
            with self.assertRaises(S.Cancelado) as c:
                S.roda_arvore([sys.executable, "-c", TEIMOSO, pidf], log, trabalho=self.w)
        self.assertNotIn("AINDA HÁ", str(c.exception))
        time.sleep(0.5)
        self.assertFalse(S._pid_vivo(int(pidf.read_text())), "o neto que ignora o pedido continuou vivo")

    def test_tempo_limite_encerra_o_neto(self):
        with self.assertRaises(S.Cancelado) as c:
            self._roda(timeout=3)
        self.assertIn("tempo-limite", str(c.exception))
        time.sleep(0.5)
        self.assertFalse(S._pid_vivo(int((self.w / "neto.pid").read_text())))

    def test_nao_encerra_outro_processo(self):
        # um processo de fora da árvore (irmão) continua vivo depois do cancelamento
        irmao = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        try:
            with self.assertRaises(S.Cancelado):
                self._roda(timeout=2)
            self.assertIsNone(irmao.poll(), "o cancelamento atingiu um processo fora da árvore")
        finally:
            irmao.kill()
            irmao.wait()

    def test_comando_normal(self):
        with open(self.w / "log.txt", "w") as log:
            r = S.roda_arvore([sys.executable, "-c", "print('oi'); raise SystemExit(3)"], log, trabalho=self.w)
        self.assertEqual(r.returncode, 3)
        self.assertIn("oi", (self.w / "log.txt").read_text())


class TestTrava(unittest.TestCase):
    def test_trava_ocupada_e_sobra(self):
        with tempfile.TemporaryDirectory() as d:
            w = Path(d)
            vivo = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
            try:
                (w / S.TRAVA).write_text(json.dumps({"pid": vivo.pid, "inicio": "x"}))
                with self.assertRaises(RuntimeError):
                    S.Trava(w).__enter__()
            finally:
                vivo.kill(); vivo.wait()
            # o dono morreu: a trava é sobra e é retomada
            with S.Trava(w):
                self.assertEqual(json.loads((w / S.TRAVA).read_text())["pid"], os.getpid())
            self.assertFalse((w / S.TRAVA).exists())


class TestPublicacao(unittest.TestCase):
    def test_troca_e_recuperacao(self):
        with tempfile.TemporaryDirectory() as d:
            final = Path(d) / "saida"
            final.mkdir(); (final / "a.txt").write_text("velho")
            novo = S.pasta_nova(final); (novo / "a.txt").write_text("novo")
            S.publicar_pasta(novo, final)
            self.assertEqual((final / "a.txt").read_text(), "novo")
            self.assertFalse(final.with_name("saida.anterior").exists())
            # troca interrompida entre os dois renames: a final sumiu, a anterior existe
            final.rename(final.with_name("saida.anterior"))
            S.pasta_nova(final)    # .novo pela metade
            msg = S.recupera_pasta(final)
            self.assertIn("anterior voltou", msg)
            self.assertEqual((final / "a.txt").read_text(), "novo")
            self.assertFalse(final.with_name("saida.novo").exists())

    def test_impressao_muda_com_conteudo(self):
        with tempfile.TemporaryDirectory() as d:
            w = Path(d); (w / "p").mkdir(); (w / "p" / "x").write_text("1")
            i = S.Impressoes(w); a = i.pasta(w / "p")
            time.sleep(0.05); (w / "p" / "x").write_text("2")
            self.assertNotEqual(a, S.Impressoes(w).pasta(w / "p"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
