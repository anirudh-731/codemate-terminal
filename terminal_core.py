# terminal_core.py
import os
import shutil
import psutil
from typing import Optional


class Terminal:
    def __init__(self, root: Optional[str] = None):
        self.root = os.path.abspath(root or os.getcwd())
        self.cwd = self.root
        self.history = []

    def _abspath_within_root(self, path: Optional[str]):
        if not path:
            return self.cwd
        if os.path.isabs(path):
            abs_path = os.path.abspath(path)
        else:
            abs_path = os.path.abspath(os.path.join(self.cwd, path))
        root_norm = os.path.normcase(self.root)
        abs_norm = os.path.normcase(abs_path)
        # disallow access outside project root (simple sandbox)
        if not abs_norm.startswith(root_norm):
            raise PermissionError("Access outside sandbox is not allowed.")
        return abs_path

    def ls(self, arg: Optional[str] = None):
        try:
            path = self._abspath_within_root(arg) if arg else self.cwd
            entries = os.listdir(path)
            return "\n".join(entries) if entries else "(empty)"
        except Exception as e:
            return f"ls error: {e}"

    def pwd(self):
        return self.cwd

    def cd(self, path: str):
        try:
            target = self._abspath_within_root(path)
            if not os.path.isdir(target):
                return f"cd: not a directory: {path}"
            self.cwd = target
            return ""
        except Exception as e:
            return f"cd error: {e}"

    def mkdir(self, path: str):
        try:
            target = self._abspath_within_root(path)
            os.makedirs(target, exist_ok=True)
            return ""
        except Exception as e:
            return f"mkdir error: {e}"

    def rm(self, path: str):
        try:
            target = self._abspath_within_root(path)
            if os.path.isdir(target):
                shutil.rmtree(target)
            else:
                os.remove(target)
            return ""
        except FileNotFoundError:
            return f"rm: cannot remove '{path}': No such file or directory"
        except Exception as e:
            return f"rm error: {e}"

    def touch(self, path: str):
        try:
            target = self._abspath_within_root(path)
            parent = os.path.dirname(target)
            os.makedirs(parent, exist_ok=True)
            with open(target, "a"):
                os.utime(target, None)
            return ""
        except Exception as e:
            return f"touch error: {e}"

    def cat(self, path: str):
        try:
            target = self._abspath_within_root(path)
            with open(target, "r", encoding="utf-8") as f:
                return f.read() or "(empty file)"
        except Exception as e:
            return f"cat error: {e}"

    # system monitoring
    def cpu(self):
        return f"CPU: {psutil.cpu_percent(interval=0.3)}%"

    def mem(self):
        mem = psutil.virtual_memory()
        return f"Memory: {mem.percent}% used ({self._bytes(mem.used)} / {self._bytes(mem.total)})"

    def ps(self, limit: int = 10):
        procs = []
        for pid in psutil.pids()[:limit]:
            try:
                p = psutil.Process(pid)
                procs.append(f"{pid}\t{p.name()}\t{p.status()}")
            except Exception:
                continue
        return "\n".join(procs) if procs else "(no processes)"

    def history_cmds(self):
        return "\n".join(self.history[-50:])

    def help_text(self):
        return """Commands:
ls [path]
pwd
cd <path>
mkdir <path>
rm <path>
touch <file>
cat <file>
cpu
mem
ps [limit]
history
help
exit
clear
"""

    def _bytes(self, n):
        for unit in ['B','KB','MB','GB','TB']:
            if n < 1024:
                return f"{n:.2f}{unit}"
            n /= 1024
        return f"{n:.2f}PB"

    def handle(self, line: str):
        line = (line or "").strip()
        if not line:
            return ""
        self.history.append(line)
        parts = line.split()
        cmd = parts[0]
        args = parts[1:]
        try:
            if cmd == 'ls':
                return self.ls(args[0] if args else None)
            if cmd == 'pwd':
                return self.pwd()
            if cmd == 'cd':
                return self.cd(args[0] if args else '.')
            if cmd == 'mkdir':
                return self.mkdir(args[0]) if args else "mkdir: missing operand"
            if cmd == 'rm':
                return self.rm(args[0]) if args else "rm: missing operand"
            if cmd == 'touch':
                return self.touch(args[0]) if args else "touch: missing operand"
            if cmd == 'cat':
                return self.cat(args[0]) if args else "cat: missing operand"
            if cmd == 'cpu':
                return self.cpu()
            if cmd == 'mem':
                return self.mem()
            if cmd == 'ps':
                n = int(args[0]) if args else 10
                return self.ps(n)
            if cmd == 'history':
                return self.history_cmds()
            if cmd == 'help':
                return self.help_text()
            if cmd == 'clear':
                return "__clear__"
            if cmd == 'exit':
                return "__exit__"
            return "Command not found"
        except PermissionError as e:
            return f"Permission denied: {e}"
        except Exception as e:
            return f"Error: {e}"
