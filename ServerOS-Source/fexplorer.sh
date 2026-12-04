#!/bin/bash
# ServerOS File Explorer (arrow-key navigable TUI)
# Usage: fexplorer [directory]

dir="${1:-.}"
cd "$dir" 2>/dev/null || { echo "Cannot access $dir"; exit 1; }

# Enable arrow key reading
stty -echo 2>/dev/null

while true; do
    clear
    echo "========================================"
    echo "  ServerOS File Explorer - $(pwd)"
    echo "========================================"
    echo ""
    echo "  Use arrow keys to navigate, Enter to open"
    echo "  u=up dir, n=new file, d=delete, q=quit"
    echo ""

    # Build file list
    files=()
    i=0
    for f in *; do
        [ -e "$f" ] || continue
        files[$i]="$f"
        i=$((i+1))
    done
    # Add parent dir entry
    if [ "$(pwd)" != "/" ]; then
        files[$i]=".."
        i=$((i+1))
    fi
    total=${#files[@]}

    [ "$total" -eq 0 ] && { echo "  (empty directory)"; echo ""; read -rsn1 -p "Press any key..."; continue; }

    sel=0
    while true; do
        # Redraw list
        tput cup 8 0 2>/dev/null
        for ((j=0; j<total; j++)); do
            f="${files[$j]}"
            if [ -d "$f" ]; then
                tag="[DIR]"
            elif [ -x "$f" ]; then
                tag="[EXE]"
            else
                tag="[FILE]"
            fi
            if [ "$j" -eq "$sel" ]; then
                printf "\033[7m --> %s %s\033[0m\n" "$tag" "$f"
            else
                printf "     %s %s\n" "$tag" "$f"
            fi
        done

        # Read key
        IFS= read -rsn1 key
        if [ "$key" = $'\x1b' ]; then
            read -rsn2 key2
            case "$key2" in
                "[A") # Up
                    sel=$((sel - 1))
                    [ "$sel" -lt 0 ] && sel=$((total - 1))
                    ;;
                "[B") # Down
                    sel=$((sel + 1))
                    [ "$sel" -ge "$total" ] && sel=0
                    ;;
            esac
        elif [ "$key" = "" ]; then
            # Enter
            target="${files[$sel]}"
            if [ "$target" = ".." ]; then
                cd ..
                break 2
            elif [ -d "$target" ]; then
                cd "$target"
                break 2
            elif [ -f "$target" ]; then
                stty echo 2>/dev/null
                edit "$target"
                stty -echo 2>/dev/null
                break 2
            fi
        else
            case "$key" in
                q|Q) stty echo 2>/dev/null; echo ""; echo "Goodbye!"; exit 0 ;;
                u|U) cd ..; break 2 ;;
                n|N)
                    stty echo 2>/dev/null
                    echo -n "New filename: "
                    read -r newfile
                    stty -echo 2>/dev/null
                    if [ -n "$newfile" ]; then
                        edit "$newfile"
                    fi
                    break 2
                    ;;
                d|D)
                    target="${files[$sel]}"
                    rm -rf "$target"
                    break 2
                    ;;
            esac
        fi
    done
done

stty echo 2>/dev/null
echo "Goodbye!"