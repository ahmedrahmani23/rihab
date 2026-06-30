"""
Script de build pour RIHAB SCHOOL (.exe local offline)
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
BACKEND = ROOT / "backend"
STATIC = BACKEND / "static"
DIST_EXE = BACKEND / "dist" / "RIHAB_SCHOOL.exe"


def run(cmd, cwd, shell=None):
    print(f"\n>> {' '.join(str(c) for c in cmd)}")
    use_shell = shell if shell is not None else (sys.platform == "win32" and cmd[0] in ("npm", "npm.cmd"))
    subprocess.check_call(cmd, cwd=str(cwd), shell=use_shell)


def npm_cmd():
    return "npm.cmd" if sys.platform == "win32" else "npm"


def build_frontend():
    print("=== 1/4 Compilation interface ===")
    if not (FRONTEND / "node_modules").exists():
        run([npm_cmd(), "install"], FRONTEND)
    run([npm_cmd(), "run", "build"], FRONTEND)

    src = FRONTEND / "dist"
    favicon = FRONTEND / "public" / "favicon.svg"
    if favicon.exists():
        shutil.copy2(favicon, src / "favicon.svg")

    if STATIC.exists():
        shutil.rmtree(STATIC)
    shutil.copytree(src, STATIC)
    print(f"Frontend copie vers {STATIC}")


def build_exe():
    print("\n=== 2/3 Creation executable ===")
    venv_python = BACKEND / "venv" / "Scripts" / "python.exe"
    python = venv_python if venv_python.exists() else Path(sys.executable)

    run([str(python), "-m", "pip", "install", "-r", "requirements-desktop.txt"], BACKEND)
    run([str(python), "-m", "PyInstaller", "--noconfirm", "rihab_school.spec"], BACKEND)


def create_release():
    print("\n=== 3/3 Dossier release ===")
    release = ROOT / "release"
    if release.exists():
        shutil.rmtree(release)
    release.mkdir()

    shutil.copy2(DIST_EXE, release / "RIHAB_SCHOOL.exe")

    data_dir = release / "RIHAB_SCHOOL_Data"
    (data_dir / "uploads" / "photos").mkdir(parents=True)
    (data_dir / "backups").mkdir(parents=True)

    readme = release / "LISEZMOI.txt"
    readme.write_text(
        "RIHAB SCHOOL v1.1 - Logiciel local (sans internet)\n"
        "==================================================\n\n"
        "DEMARRAGE:\n"
        "  1. Double-cliquez RIHAB_SCHOOL.exe\n"
        "  2. Attendez l'ouverture de la fenetre (5-10 secondes)\n"
        "  3. Connectez-vous avec admin / admin123\n\n"
        "COMPTES:\n"
        "  admin / admin123       (Administrateur Technique)\n"
        "  secretaire / secret123 (Secretaire)\n"
        "  comptable / compta123  (Comptable)\n\n"
        "DONNEES (dossier RIHAB_SCHOOL_Data):\n"
        "  rihab_school.db  - Base SQLite\n"
        "  uploads/         - Photos\n"
        "  backups/         - Sauvegardes\n"
        "  app.log          - Journal en cas de probleme\n\n"
        "Si la fenetre ne s'ouvre pas:\n"
        "  - Consultez app.log\n"
        "  - Installez Microsoft Edge WebView2\n"
        "  - L'app peut s'ouvrir dans le navigateur automatiquement\n\n"
        "IMPORTANT: Gardez RIHAB_SCHOOL.exe et RIHAB_SCHOOL_Data au meme endroit.\n",
        encoding="utf-8",
    )
    print(f"Release prete: {release}")


if __name__ == "__main__":
    build_frontend()
    build_exe()
    create_release()
    print("\n=== BUILD TERMINE ===")
    print(f"Executable: {DIST_EXE}")
