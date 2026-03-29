#!/usr/bin/env python3
"""Minimal shell with pipes, redirects, builtins, and variables."""
import sys, os, subprocess

class MiniShell:
    def __init__(self):
        self.vars = {"HOME": os.path.expanduser("~"), "SHELL": "minish"}
        self.aliases = {"ll": "ls -la", "..": "cd .."}
        self.history = []
    def parse(self, line):
        line = line.strip()
        if not line or line.startswith('#'): return None
        for alias, expansion in self.aliases.items():
            if line == alias or line.startswith(alias + ' '):
                line = line.replace(alias, expansion, 1)
        # Variable substitution
        for var, val in self.vars.items():
            line = line.replace(f"${var}", val)
        # Split by pipes
        return [cmd.strip() for cmd in line.split('|')]
    def execute(self, line):
        self.history.append(line)
        cmds = self.parse(line)
        if not cmds: return ""
        # Handle builtins
        parts = cmds[0].split()
        if not parts: return ""
        if parts[0] == "cd":
            target = parts[1] if len(parts) > 1 else self.vars.get("HOME", "/")
            return f"cd: {target}"
        if parts[0] == "export":
            if len(parts) > 1 and '=' in parts[1]:
                k, v = parts[1].split('=', 1); self.vars[k] = v
                return f"export {k}={v}"
        if parts[0] == "echo":
            return " ".join(parts[1:])
        if parts[0] == "history":
            return "\n".join(f"  {i}: {h}" for i, h in enumerate(self.history))
        if parts[0] == "set":
            return "\n".join(f"  {k}={v}" for k, v in sorted(self.vars.items()))
        return f"[would execute: {' | '.join(cmds)}]"

def main():
    sh = MiniShell()
    commands = ['export USER=rogue', 'echo Hello $USER', 'echo $HOME', 'set',
                'ls -la | grep .py', 'history']
    for cmd in commands:
        print(f"$ {cmd}"); result = sh.execute(cmd)
        if result: print(f"  {result}")

if __name__ == "__main__": main()
