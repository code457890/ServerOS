#!/bin/bash
# ServerOS System Info - live monitoring
# Type 'exit' or 'q' to quit

while true; do
    clear
    echo "========================================"
    echo "       ServerOS System Monitor"
    echo "========================================"
    echo ""
    echo "Hostname: $(hostname)"
    echo "OS: ServerOS Linux v1.0"
    echo "Kernel: $(uname -r)"
    echo "Uptime: $(uptime -p 2>/dev/null || uptime)"
    echo ""
    echo "--- CPU ---"
    echo "Load: $(cat /proc/loadavg)"
    echo "Cores: $(nproc)"
    echo ""
    echo "--- Memory ---"
    free -h 2>/dev/null || cat /proc/meminfo | head -3
    echo ""
    echo "--- Network ---"
    ip -4 addr show 2>/dev/null | grep -E "inet |^[0-9]" || ifconfig 2>/dev/null | head -10
    echo ""
    echo "--- Traffic ---"
    cat /proc/net/dev 2>/dev/null | grep -v "Inter\|face" | awk '{print $1, "RX:", $2, "TX:", $10}'
    echo ""
    echo "--- Disk ---"
    df -h 2>/dev/null | head -5
    echo ""
    echo "Type 'exit' or 'q' to quit, refreshing in 2s..."
    read -t 2 -n 1 key
    if [ "$key" = "q" ] || [ "$key" = "Q" ]; then
        break
    fi
done
echo "Exited."