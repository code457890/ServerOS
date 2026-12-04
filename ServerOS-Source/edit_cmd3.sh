#!/bin/sh
# ServerOS editor - wraps vim with color and Ctrl+Q to quit
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
# Disable flow control so Ctrl+Q can be used
stty -ixon 2>/dev/null
vim -c "syntax on" -c "set number" -c "nnoremap <C-q> :wq<CR>" -c "inoremap <C-q> <Esc>:wq<CR>" "$1"
stty ixon 2>/dev/null