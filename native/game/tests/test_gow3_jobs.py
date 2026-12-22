# SPDX-License-Identifier: GPL-2.0-only
"""Testes do gow3_jobs.py sem o jogo: roteiro e contagem de cobertura com um ELF sintético.

    python native/game/tests/test_gow3_jobs.py
"""
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gow3_jobs as J  # noqa: E402


def elf_sintetico(blocos: dict) -> bytes:
    """ELF64 big-endian com um PT_LOAD em 0x10000 (arquivo 0x1000) contendo os blocos {va: bytes}."""
    corpo = bytearray(0x3000)
    for va, b in blocos.items():
        corpo[va - 0x10000 + 0x1000: va - 0x10000 + 0x1000 + len(b)] = b
    cab = bytearray(0x40)
    cab[:4] = b"\x7fELF"; cab[4] = 2; cab[5] = 1
    struct.pack_into(">Q", cab, 0x20, 0x40)          # phoff
    struct.pack_into(">H", cab, 0x38, 1)             # phnum
    ph = struct.pack(">IIQQQQQQ", 1, 5, 0x1000, 0x10000, 0x10000, 0x2000, 0x2000, 0x10)
    out = bytearray(cab + ph)
    out += b"\0" * (0x1000 - len(out))
    return bytes(out + corpo[0x1000:])


class TestJobs(unittest.TestCase):
    def test_roteiro(self):
        r = J.roteiro_padrao(300)
        ev = r.split(",")
        self.assertLessEqual(len(ev), 256)
        self.assertTrue(ev[0].startswith("15:0x4000"))
        self.assertIn("225:0x8000", ev)
        self.assertTrue(all(float(e.split(":")[0]) < 300 for e in ev))

    def test_roteiro_horda(self):
        ev = J.roteiro_horda(420).split(",")
        self.assertLessEqual(len(ev), 256)
        self.assertEqual(ev[:5], ["15.5:0x0040", "18.5:0x4000", "23.5:0x4000", "28.5:0x4000", "33.5:0x4000"])
        golpes = [float(e.split(":")[0]) for e in ev[5:]]
        self.assertGreater(golpes[-1], 400)          # os ataques cobrem a rodada inteira
        self.assertTrue(all(abs(g - x) > 0.5 for g in golpes for x in (18.5, 23.5, 28.5, 33.5)))

    def test_roteiro_horda_falha_sem_autosave(self):
        ok = {"menu": True, "carrega_autosave": True}
        self.assertIsNone(J.roteiro_falhou("horda", ok))
        self.assertIsNone(J.roteiro_falhou("", {"menu": True, "carrega_autosave": False}))
        self.assertIn("AUTOSAVE", J.roteiro_falhou("horda", {"menu": True, "carrega_autosave": False}))
        self.assertIn("menu", J.roteiro_falhou("horda", {"menu": False, "carrega_autosave": False}))
        log = "x [cellSaveData] LOAD complete for 'BCES00510-AUTOSAVE' y"
        self.assertRegex(log, J.SINAIS["carrega_autosave"])
        self.assertNotRegex("[cellSaveData] LOAD dir='BCES00510-AUTOSAVE' (", J.SINAIS["carrega_autosave"])

    def test_cobertura(self):
        hdr_a = bytes(range(16)); hdr_b = bytes(range(16, 32))
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "e.elf").write_bytes(elf_sintetico({0x10100: hdr_a, 0x10900: hdr_b}))
            mani = [{"name": "jobmod_aaaa_e0080", "ea": 0x10100, "base": 0x4000, "size": 0x800, "funcs": 3},
                    {"name": "jobmod_bbbb_e0080", "ea": 0x10900, "base": 0x4000, "size": 0x800, "funcs": 5}]
            (d / "pcs.txt").write_text(
                f"1 0x04010 res=0/0,0/0 hdr={hdr_a.hex().upper()} at=00\n"
                f"1 0x04020 res=0/0,0/0 hdr={hdr_a.hex().upper()} at=00\n"
                f"1 0x00A68 res=0/0,0/0 hdr={'00' * 16} at=00\n"
                f"1 0x04040 res=0/0,0/0 hdr={'AB' * 16} at=00\n"
                f"1 0x04050 res=0/0,0/0 hdr={'AB' * 15}A at=00\n"     # linha cortada (escrita de várias threads)
                f"1 0x16410 res=0/0,0/0 hdr={hdr_a.hex().upper()} at=00\n"   # código carregado fora da imagem
                f"1 0x0\n")
            (d / "falhas.txt").write_text(
                f"1 0x04100 res=0/0,0/0 hdr={hdr_b.hex().upper()}\n"
                f"1 0x09000 res=0/0,0/0 hdr={hdr_b.hex().upper()}\n")      # fora da imagem do módulo
            c = J.cobertura(d / "e.elf", mani, d / "pcs.txt", d / "falhas.txt")
        self.assertEqual(c["por_modulo"]["jobmod_aaaa_e0080"]["interp"], 2)
        self.assertEqual(c["por_modulo"]["jobmod_bbbb_e0080"]["sem_destino"], 1)
        self.assertEqual(c["sem_destino_fora_da_imagem"], 1)
        self.assertEqual(c["interp_fora_da_imagem"], 1)
        self.assertEqual(c["paginas_fora_da_imagem"], {"jobmod_aaaa_e0080": ["0x16000"], "jobmod_bbbb_e0080": ["0x9000"]})
        self.assertEqual(c["abaixo_de_0x4000"], 1)
        self.assertEqual(c["interp_fora_de_modulo"], 1)
        self.assertEqual(c["cabecalhos_desconhecidos"], 1)
        self.assertEqual(c["modulos_com_entradas_no_interpretador"], 2)
        self.assertEqual(c["linhas_invalidas"], 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
