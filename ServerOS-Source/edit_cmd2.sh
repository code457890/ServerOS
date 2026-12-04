#!/bin/sh
# ServerOS editor - wraps vim with color
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
vim -c "syntax on" -c "set number" "$1"
" path="C:\Users\fredd\myos\edit_cmd2.sh