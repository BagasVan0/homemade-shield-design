cd "$(dirname "$0")"
PATH="$PWD/venv/bin:$PATH" exec venv/bin/python nuke/optimizer.py "$@"