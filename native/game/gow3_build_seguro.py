# SPDX-License-Identifier: GPL-2.0-only
"""Cancelamento seguro do gow3_build.py: processos, trava, publicação atômica, registro e retomada.

- Cada comando roda no seu próprio grupo de processos. Um cancelamento (Ctrl+C, o arquivo <trabalho>/CANCELAR ou um
  tempo-limite) encerra só a árvore daquela execução: primeiro o pedido gentil (CTRL_BREAK / SIGINT, que o ninja
  repassa aos compiladores e com o qual apaga as saídas pela metade), depois, se ela não sair, taskkill /T /F no PID
  dela (POSIX: SIGKILL no grupo). Lição de 09/12: parar só o processo pai deixou o laço e o jogo rodando.
- Trava <trabalho>/.gow3_build.lock com o PID: duas execuções não escrevem na mesma pasta. Trava de um PID que não
  existe mais é sobra de uma execução interrompida e é retomada.
- Saídas geradas numa pasta <saída>.novo e trocadas no fim (publicar_pasta); a anterior só sai depois que a nova está
  no lugar. Uma troca interrompida é desfeita na próxima execução (recupera_pasta).
- logs/execucoes.jsonl: uma linha por etapa com início, fim, resultado (ok / falhou / cancelado), motivo, entradas e
  saídas (impressões SHA-256). --retomar pula uma etapa só quando a última execução dela terminou ok, as entradas de
  agora coincidem com as registradas e as saídas ainda são as que ela publicou.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

CANCELAR = "CANCELAR"
TRAVA = ".gow3_build.lock"


class Cancelado(RuntimeError):
    """A etapa foi interrompida de propósito (Ctrl+C, <trabalho>/CANCELAR ou tempo-limite)."""


# ------------------------------------------------------------------------------------------------- processos

def _pid_vivo(pid: int) -> bool:
    if pid <= 0:
        return False
    if os.name == "nt":
        import ctypes
        k32 = ctypes.windll.kernel32
        h = k32.OpenProcess(0x1000, False, pid)          # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = k32.GetExitCodeProcess(h, ctypes.byref(code))
        k32.CloseHandle(h)
        return bool(ok) and code.value == 259             # STILL_ACTIVE
    try:
        os.kill(pid, 0)                                   # no Windows os.kill(pid, 0) ENCERRARIA o processo
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


class _Job:
    """Windows: Job Object com os descendentes do comando (os filhos entram sozinhos no job do pai). Lição de 17/12:
    o CTRL_BREAK encerrou o cmake, mas 26 compiladores filhos do ninja continuaram vivos; taskkill /T não acha os
    filhos de um pai que já saiu. KILL_ON_JOB_CLOSE: se o gow3_build morrer, o Windows encerra a árvore também."""

    def __init__(self):
        import ctypes
        from ctypes import wintypes as w
        self.ct, self.k32 = ctypes, ctypes.WinDLL("kernel32", use_last_error=True)
        self.k32.CreateJobObjectW.restype = w.HANDLE
        self.h = self.k32.CreateJobObjectW(None, None)
        if not self.h:
            raise OSError(ctypes.get_last_error(), "CreateJobObjectW")

        class BASIC(ctypes.Structure):
            _fields_ = [("a", ctypes.c_int64), ("b", ctypes.c_int64), ("LimitFlags", w.DWORD), ("c", ctypes.c_size_t),
                        ("d", ctypes.c_size_t), ("e", w.DWORD), ("f", ctypes.c_size_t), ("g", w.DWORD), ("h", w.DWORD)]

        class EXT(ctypes.Structure):
            _fields_ = [("Basic", BASIC), ("Io", ctypes.c_uint64 * 6), ("m", ctypes.c_size_t * 4)]

        info = EXT()
        info.Basic.LimitFlags = 0x2000                      # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not self.k32.SetInformationJobObject(w.HANDLE(self.h), 9, ctypes.byref(info), ctypes.sizeof(info)):
            raise OSError(ctypes.get_last_error(), "SetInformationJobObject")

    def poe(self, proc: subprocess.Popen):
        """Coloca o processo (criado suspenso) no job e o solta."""
        from ctypes import wintypes as w
        if not self.k32.AssignProcessToJobObject(w.HANDLE(self.h), w.HANDLE(int(proc._handle))):
            raise OSError(self.ct.get_last_error(), "AssignProcessToJobObject")
        self.ct.WinDLL("ntdll").NtResumeProcess(w.HANDLE(int(proc._handle)))

    def ativos(self) -> int:
        from ctypes import wintypes as w

        class ACC(self.ct.Structure):
            _fields_ = [("t", self.ct.c_int64 * 4), ("TotalPageFaultCount", w.DWORD), ("TotalProcesses", w.DWORD),
                        ("ActiveProcesses", w.DWORD), ("TotalTerminatedProcesses", w.DWORD)]
        a = ACC()
        if not self.k32.QueryInformationJobObject(w.HANDLE(self.h), 1, self.ct.byref(a), self.ct.sizeof(a), None):
            return -1
        return a.ActiveProcesses

    def encerra(self):
        from ctypes import wintypes as w
        self.k32.TerminateJobObject(w.HANDLE(self.h), 1)

    def fecha(self):
        from ctypes import wintypes as w
        if self.h:
            self.k32.CloseHandle(w.HANDLE(self.h))
            self.h = None


def _grupo_vivo(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
        return True
    except OSError:
        return False


def encerra_arvore(proc: subprocess.Popen, job: "_Job | None" = None, gentil_s: float = 15.0) -> str:
    """Encerra o processo e todos os descendentes dele (e só eles): primeiro o pedido de parada (o ninja repassa aos
    compiladores e apaga as saídas pela metade), depois, se ainda houver alguém da árvore vivo, encerra à força o job
    (Windows) / o grupo (POSIX). Devolve como saiu."""
    def resta() -> bool:
        if os.name == "nt" and job is not None:
            return proc.poll() is None or job.ativos() > 0
        if os.name != "nt":
            return proc.poll() is None or _grupo_vivo(proc.pid)
        return proc.poll() is None
    if not resta():
        return "já tinha saído"
    try:
        if os.name == "nt":
            proc.send_signal(signal.CTRL_BREAK_EVENT)     # vai ao grupo criado com CREATE_NEW_PROCESS_GROUP
        else:
            os.killpg(proc.pid, signal.SIGINT)
    except (OSError, ValueError):
        pass
    t0 = time.monotonic()
    while time.monotonic() - t0 < gentil_s and resta():
        time.sleep(0.2)
    if not resta():
        return "saiu com o pedido de parada (árvore inteira)"
    if os.name == "nt":
        if job is not None:
            job.encerra()
        else:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except OSError:
            pass
    try:
        proc.wait(30)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(30)
    t1 = time.monotonic()
    while time.monotonic() - t1 < 10 and resta():
        time.sleep(0.2)
    return "encerrada à força (árvore do PID %d%s)" % (proc.pid, "" if not resta() else "; AINDA HÁ PROCESSOS VIVOS")


def verifica_cancelamento(trabalho: Path):
    """Para trechos longos em Python (sem processo filho): levanta Cancelado se pediram para parar."""
    if (trabalho / CANCELAR).exists():
        raise Cancelado(f"pedido de cancelamento ({trabalho / CANCELAR})")


def roda_arvore(cmd, log, env=None, cwd=None, timeout=None, trabalho: Path | None = None, sondagem_s: float = 0.5):
    """subprocess.run com o filho num grupo próprio e cancelamento da árvore. log = arquivo aberto (stdout+stderr).
    Levanta Cancelado (depois de encerrar a árvore) se pedirem para parar; devolve CompletedProcess."""
    kw = {}
    job = None
    if os.name == "nt":
        job = _Job()
        kw["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP | 0x4     # 0x4 = CREATE_SUSPENDED: entra no job antes de rodar
    else:
        kw["start_new_session"] = True
    try:
        proc = subprocess.Popen([str(c) for c in cmd], stdout=log, stderr=subprocess.STDOUT, env=env, cwd=cwd, **kw)
        if job is not None:
            try:
                job.poe(proc)
            except OSError:
                proc.kill(); proc.wait()
                raise
        t0 = time.monotonic()
        motivo = None
        try:
            while True:
                try:
                    rc = proc.wait(sondagem_s)
                    return subprocess.CompletedProcess(proc.args, rc)
                except subprocess.TimeoutExpired:
                    pass
                if trabalho is not None and (trabalho / CANCELAR).exists():
                    motivo = f"pedido de cancelamento ({trabalho / CANCELAR})"
                elif timeout is not None and time.monotonic() - t0 > timeout:
                    motivo = f"tempo-limite de {timeout} s"
                if motivo:
                    break
        except KeyboardInterrupt:
            motivo = "Ctrl+C"
        como = encerra_arvore(proc, job)
        raise Cancelado(f"{motivo}; processo {como}")
    finally:
        if job is not None:
            job.fecha()     # KILL_ON_JOB_CLOSE: nada da árvore sobrevive ao fim do comando


# ------------------------------------------------------------------------------------------------- trava

class Trava:
    def __init__(self, trabalho: Path):
        self.path = trabalho / TRAVA
        self.tomada = False

    def __enter__(self):
        for _ in range(2):
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            except FileExistsError:
                try:
                    info = json.loads(self.path.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    info = {}
                pid = int(info.get("pid", 0) or 0)
                if _pid_vivo(pid) and pid != os.getpid():
                    raise RuntimeError(f"outra execução do gow3_build usa {self.path.parent} (PID {pid}, desde "
                                       f"{info.get('inicio', '?')}); espere ela terminar ou crie {CANCELAR} nessa pasta")
                self.path.unlink(missing_ok=True)          # sobra de execução interrompida
                continue
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump({"pid": os.getpid(), "inicio": time.strftime("%Y-%m-%d %H:%M:%S")}, f)
            self.tomada = True
            return self
        raise RuntimeError(f"não consegui tomar a trava {self.path}")

    def __exit__(self, *exc):
        if self.tomada:
            self.path.unlink(missing_ok=True)
        return False


# ------------------------------------------------------------------------------------------------- impressões

class Impressoes:
    """SHA-256 de arquivos com cache por (caminho, tamanho, mtime) em <trabalho>/.hashes.json."""

    def __init__(self, trabalho: Path):
        self.path = trabalho / ".hashes.json"
        try:
            self.cache = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            self.cache = {}

    def arquivo(self, p: Path) -> str:
        st = p.stat()
        chave = str(p.resolve())
        c = self.cache.get(chave)
        if c and c[0] == st.st_size and c[1] == st.st_mtime_ns:
            return c[2]
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for bloco in iter(lambda: f.read(1 << 20), b""):
                h.update(bloco)
        self.cache[chave] = [st.st_size, st.st_mtime_ns, h.hexdigest()]
        return h.hexdigest()

    def pasta(self, d: Path, padrao: str = "*") -> str:
        """Impressão de uma pasta: nomes relativos + SHA de cada arquivo (ordem fixa)."""
        h = hashlib.sha256()
        for p in sorted(x for x in d.rglob(padrao) if x.is_file()):
            h.update(p.relative_to(d).as_posix().encode() + b"\0" + self.arquivo(p).encode() + b"\n")
        return h.hexdigest()

    def valor(self, v) -> str:
        return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()

    def salva(self):
        try:
            tmp = self.path.with_suffix(".novo")
            tmp.write_text(json.dumps(self.cache), encoding="utf-8")
            os.replace(tmp, self.path)
        except OSError:
            pass


def estado_git(repo: Path) -> str:
    """HEAD + diff (inclusive não rastreados de código) de um checkout: muda quando o código de qualquer ferramenta muda."""
    try:
        head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        diff = subprocess.run(["git", "-C", str(repo), "diff", "HEAD"], capture_output=True).stdout
        novos = subprocess.run(["git", "-C", str(repo), "ls-files", "--others", "--exclude-standard"],
                               capture_output=True, text=True).stdout
    except OSError:
        return "sem-git"
    return head + ":" + hashlib.sha256(diff + novos.encode()).hexdigest()[:16]


# ------------------------------------------------------------------------------------------------- publicação

def recupera_pasta(final: Path) -> str | None:
    """Desfaz uma troca interrompida: sem a final e com a .anterior, a anterior volta. Uma .novo é sempre sobra."""
    anterior = final.with_name(final.name + ".anterior")
    novo = final.with_name(final.name + ".novo")
    msg = None
    if not final.exists() and anterior.exists():
        anterior.rename(final)
        msg = f"{final.name}: troca interrompida desfeita (a anterior voltou)"
    elif anterior.exists():
        shutil.rmtree(anterior, ignore_errors=True)
    if novo.exists():
        shutil.rmtree(novo, ignore_errors=True)
        msg = (msg + "; " if msg else "") + f"{novo.name} incompleta descartada"
    return msg


def pasta_nova(final: Path) -> Path:
    novo = final.with_name(final.name + ".novo")
    if novo.exists():
        shutil.rmtree(novo)
    novo.mkdir(parents=True)
    return novo


def publicar_pasta(novo: Path, final: Path):
    anterior = final.with_name(final.name + ".anterior")
    if anterior.exists():
        shutil.rmtree(anterior)
    if final.exists():
        final.rename(anterior)
    novo.rename(final)
    shutil.rmtree(anterior, ignore_errors=True)


def publicar_arquivos(arquivos: list[Path], destino: Path, manifesto: dict):
    """Copia os arquivos para <destino>.novo, grava manifesto.json e troca pela pasta publicada."""
    recupera_pasta(destino)
    novo = pasta_nova(destino)
    for a in arquivos:
        shutil.copy2(a, novo / a.name)
    (novo / "manifesto.json").write_text(json.dumps(manifesto, indent=1, ensure_ascii=False), encoding="utf-8")
    publicar_pasta(novo, destino)


# ------------------------------------------------------------------------------------------------- registro

class Registro:
    def __init__(self, trabalho: Path):
        (trabalho / "logs").mkdir(parents=True, exist_ok=True)
        self.path = trabalho / "logs" / "execucoes.jsonl"

    def grava(self, linha: dict):
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")

    def ultima(self, etapa: str, resultado: str | None = None) -> dict | None:
        """Último fim registrado da etapa (só com esse resultado, se dado)."""
        ult = None
        try:
            with open(self.path, encoding="utf-8") as f:
                for ln in f:
                    try:
                        d = json.loads(ln)
                    except ValueError:
                        continue
                    if d.get("etapa") == etapa and d.get("fase") == "fim" and resultado in (None, d.get("resultado")):
                        ult = d
        except OSError:
            pass
        return ult
