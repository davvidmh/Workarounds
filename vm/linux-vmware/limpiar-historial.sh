#!/bin/sh
set -eu

history_file="$HOME/.zsh_history"

if [ -L "$history_file" ] || { [ -e "$history_file" ] && [ ! -f "$history_file" ]; }; then
    printf '%s\n' 'El historial de Zsh no es un archivo regular.' >&2
    exit 1
fi

if [ -f "$history_file" ]; then
    : > "$history_file"
fi
printf '%s\n' 'Historial de Zsh vaciado.'
