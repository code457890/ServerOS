#!/bin/sh
# ServerOS editor - wraps vim
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
vim "$1"
