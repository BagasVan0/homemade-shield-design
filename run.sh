cd "$(dirname "$0")"
script=nuke/optimizer.py
case "$1" in *.py) script="$1"; shift ;; esac
PATH="$PWD/venv/bin:$PATH" exec venv/bin/python "$script" "$@"