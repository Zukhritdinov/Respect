import os
import subprocess
import sys


def test_migratsiyalar_modelga_mos(tmp_path):
    muhit = os.environ | {"DATABASE_URL": f"sqlite+aiosqlite:///{(tmp_path / 'm.db').as_posix()}", "PYTHONUTF8": "1"}
    for buyruq in (["upgrade", "head"], ["check"], ["downgrade", "base"], ["upgrade", "head"]):
        p = subprocess.run([sys.executable, "-m", "alembic", *buyruq], env=muhit, capture_output=True, text=True, encoding="utf8")
        assert p.returncode == 0, p.stdout + p.stderr
