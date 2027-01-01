"""Owner-run fast-forward updates with health-gated activation."""

import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = Path(
    os.environ.get("BBS_STATE", Path.home() / ".local/state/bedtime-battle-stories")
)


def git(*args):
    return subprocess.check_output(
        ["git", *args], cwd=ROOT, text=True, timeout=120
    ).strip()


def write(name, value):
    tmp = STATE / (name + ".tmp")
    tmp.write_text(value + "\n")
    tmp.replace(STATE / name)


def read(name, default=""):
    p = STATE / name
    return p.read_text().strip() if p.exists() else default


def restart():
    subprocess.run(
        ["systemctl", "--user", "restart", "bedtime-battle-stories.service"],
        check=True,
        timeout=90,
    )
    host = os.getenv("BBS_HOST", "0.0.0.0")
    if host == "0.0.0.0":
        host = "127.0.0.1"
    if host == "::":
        host = "::1"
    if ":" in host:
        host = f"[{host}]"
    url = f"http://{host}:{os.getenv('BBS_PORT', '8502')}/healthz"
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    for _ in range(45):
        try:
            with client.open(url, timeout=2) as r:
                if json.load(r).get("ok"):
                    return
        except (OSError, ValueError):
            pass
        time.sleep(1)
    raise RuntimeError("Health check failed")


def preflight(env):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [
                str(Path(env) / "bin/python"),
                "-c",
                "from app.main import initialize_database; from app.recordings import canonical; canonical(); initialize_database()",
            ],
            cwd=ROOT,
            check=True,
            env={**os.environ, "BBS_DB_PATH": tmp + "/preflight.sqlite3"},
            timeout=120,
        )


def update(mode):
    STATE.mkdir(parents=True, exist_ok=True)
    old = git("rev-parse", "HEAD")
    venv = read("venv", os.getenv("BBS_VENV", ".venv"))
    if mode == "--auto" and read("hold"):
        print("Paused after rollback")
        return
    branch = git("branch", "--show-current")
    if branch != "main" and not (branch == "" and read("detached") == old):
        raise ValueError("Expected deployed main checkout")
    if git("status", "--porcelain"):
        raise ValueError("Refusing a dirty working tree")
    if mode == "--rollback":
        target, env = json.loads(read("previous"))
        write("hold", "manual")
    else:
        git("fetch", "origin", "main")
        target = git("rev-parse", "FETCH_HEAD")
        if target == old:
            print("Already current", old)
            return
        if mode == "--auto" and target == read("rejected"):
            print("Skipping rejected commit", target)
            return
        git("merge-base", "--is-ancestor", old, target)
        env = venv
    print("Deploying", old, "->", target, flush=True)
    switched = False
    try:
        if mode == "--rollback":
            git("switch", "--no-overwrite-ignore", "--detach", target)
        else:
            git("merge", "--no-overwrite-ignore", "--ff-only", target)
        switched = True
        if mode != "--rollback" and git(
            "diff", "--name-only", old, target, "--", "requirements.txt"
        ):
            env = str(STATE / "venvs" / target)
            subprocess.run([sys.executable, "-m", "venv", env], check=True)
            subprocess.run(
                [env + "/bin/python", "-m", "pip", "install", "-r", "requirements.txt"],
                cwd=ROOT,
                check=True,
                timeout=600,
            )
        preflight(env)
        write("venv", env)
        restart()
    except Exception:
        if switched:
            write("rejected", target)
            git("switch", "--no-overwrite-ignore", "--detach", old)
            write("detached", old)
            write("venv", venv)
            print("Restoring", old, flush=True)
            restart()
        raise
    write("previous", json.dumps([old, venv]))
    write("detached", target if not git("branch", "--show-current") else "")
    if mode != "--rollback":
        write("hold", "")
        write("rejected", "")
    print("Healthy", target)


if __name__ == "__main__":
    update(sys.argv[1] if len(sys.argv) > 1 else "--force")
