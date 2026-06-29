from __future__ import annotations

import datetime as _dt
import platform
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Iterable


def run_command(args: Iterable[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        list(args),
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def safe_text(value: str) -> str:
    return value.strip().replace("\n", " | ").replace("\r", "")


def write_log(log_path: Path, status: str, message: str = "") -> None:
    timestamp = _dt.datetime.now().isoformat(timespec="seconds")
    line = f"{timestamp} {status}"
    if message:
        line += f" {message}"
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(line + "\n")


def print_and_log(log_path: Path, status: str, message: str = "") -> None:
    if message:
        print(f"{status}: {message}")
    else:
        print(status)
    write_log(log_path, status, message)


def get_repo_root() -> Path | None:
    result = run_command(["git", "rev-parse", "--show-toplevel"])
    if result.returncode != 0:
        return None
    return Path(safe_text(result.stdout))


def main() -> int:
    repo_root = get_repo_root()
    fallback_root = Path.cwd()
    log_root = (repo_root or fallback_root) / ".codex" / "logs"
    log_root.mkdir(parents=True, exist_ok=True)
    log_path = log_root / "auto_commit_index_html.log"

    write_log(log_path, "START")
    write_log(log_path, "CONTEXT", f"repo_root={repo_root or 'UNKNOWN'}")
    write_log(log_path, "CONTEXT", f"python={sys.executable}")
    write_log(log_path, "CONTEXT", f"os={platform.platform()}")

    python_available = shutil.which(Path(sys.executable).name) is not None or Path(sys.executable).exists()
    if not python_available:
        print_and_log(log_path, "ENV_CHECK_FAILED", "PYTHON_NOT_AVAILABLE")
        return 1

    if shutil.which("git") is None:
        print_and_log(log_path, "ENV_CHECK_FAILED", "GIT_NOT_AVAILABLE")
        return 1

    if repo_root is None:
        print_and_log(log_path, "ENV_CHECK_FAILED", "NOT_A_GIT_REPO")
        return 1

    index_path = repo_root / "index.html"
    if not index_path.exists():
        print_and_log(log_path, "ENV_CHECK_FAILED", "INDEX_HTML_NOT_FOUND")
        return 1

    git_user_name = run_command(["git", "config", "--get", "user.name"], cwd=repo_root)
    git_user_email = run_command(["git", "config", "--get", "user.email"], cwd=repo_root)
    git_index_lock_exists = (repo_root / ".git" / "index.lock").exists()

    write_log(log_path, "CONTEXT", f"git_user_name={safe_text(git_user_name.stdout) or 'MISSING'}")
    write_log(log_path, "CONTEXT", f"git_user_email={safe_text(git_user_email.stdout) or 'MISSING'}")
    write_log(log_path, "CONTEXT", f"git_index_lock_exists={git_index_lock_exists}")

    if git_user_name.returncode != 0 or not safe_text(git_user_name.stdout):
        print_and_log(log_path, "ENV_CHECK_FAILED", "GIT_USER_NAME_MISSING")
        return 1

    if git_user_email.returncode != 0 or not safe_text(git_user_email.stdout):
        print_and_log(log_path, "ENV_CHECK_FAILED", "GIT_USER_EMAIL_MISSING")
        return 1

    if git_index_lock_exists:
        print_and_log(log_path, "ENV_CHECK_FAILED", "GIT_INDEX_LOCK_EXISTS")
        return 1

    write_log(log_path, "ENV_CHECK_OK")

    status_result = run_command(["git", "status", "--porcelain", "--", "index.html"], cwd=repo_root)
    if status_result.returncode != 0:
        print_and_log(log_path, "ENV_CHECK_FAILED", f"GIT_STATUS_FAILED {safe_text(status_result.stderr)}")
        return 1

    if not safe_text(status_result.stdout):
        print_and_log(log_path, "NO_INDEX_HTML_CHANGE")
        return 0

    write_log(log_path, "INDEX_HTML_CHANGED", safe_text(status_result.stdout))

    add_result = run_command(["git", "add", "--", "index.html"], cwd=repo_root)
    if add_result.returncode != 0:
        print_and_log(log_path, "GIT_COMMIT_FAILED", f"GIT_ADD_FAILED {safe_text(add_result.stderr)}")
        return 1

    pre_commit_check = run_command([sys.executable, "-m", "pre_commit", "--version"], cwd=repo_root)
    if pre_commit_check.returncode == 0:
        pre_commit_run = run_command(
            [sys.executable, "-m", "pre_commit", "run", "--files", "index.html"],
            cwd=repo_root,
        )
        if pre_commit_run.returncode != 0:
            details = safe_text(pre_commit_run.stdout or pre_commit_run.stderr)
            print_and_log(log_path, "PRE_COMMIT_FAILED", details)
            return 1
    else:
        print_and_log(log_path, "PRE_COMMIT_NOT_INSTALLED_SKIP")

    add_again_result = run_command(["git", "add", "--", "index.html"], cwd=repo_root)
    if add_again_result.returncode != 0:
        print_and_log(log_path, "GIT_COMMIT_FAILED", f"GIT_ADD_FAILED {safe_text(add_again_result.stderr)}")
        return 1

    staged_index_result = run_command(["git", "diff", "--cached", "--quiet", "--", "index.html"], cwd=repo_root)
    if staged_index_result.returncode == 0:
        print_and_log(log_path, "NO_STAGED_INDEX_HTML_CHANGE")
        return 0
    if staged_index_result.returncode not in (0, 1):
        print_and_log(
            log_path,
            "GIT_COMMIT_FAILED",
            f"STAGED_DIFF_CHECK_FAILED {safe_text(staged_index_result.stderr)}",
        )
        return 1

    staged_files_result = run_command(["git", "diff", "--cached", "--name-only"], cwd=repo_root)
    if staged_files_result.returncode != 0:
        print_and_log(
            log_path,
            "GIT_COMMIT_FAILED",
            f"STAGED_FILE_LIST_FAILED {safe_text(staged_files_result.stderr)}",
        )
        return 1

    staged_files = [line.strip() for line in staged_files_result.stdout.splitlines() if line.strip()]
    if staged_files != ["index.html"]:
        staged_summary = ",".join(staged_files) if staged_files else "NONE"
        print_and_log(log_path, "GIT_COMMIT_FAILED", f"OTHER_STAGED_FILES_PRESENT {staged_summary}")
        return 1

    commit_result = run_command(["git", "commit", "-m", "auto: update index.html"], cwd=repo_root)
    if commit_result.returncode != 0:
        details = safe_text(commit_result.stderr or commit_result.stdout)
        print_and_log(log_path, "GIT_COMMIT_FAILED", details)
        return 1

    hash_result = run_command(["git", "rev-parse", "HEAD"], cwd=repo_root)
    commit_hash = safe_text(hash_result.stdout) if hash_result.returncode == 0 else "UNKNOWN"
    print_and_log(log_path, "COMMIT_SUCCESS", commit_hash)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
