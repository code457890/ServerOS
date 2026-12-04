#!/bin/bash
# mkrootfs.sh — Build the complete Linux rootfs skeleton with custom commands
set -e

ROOTFS="$1"
if [ -z "$ROOTFS" ]; then
    ROOTFS="build/rootfs"
fi

echo "=== Building Linux rootfs at $ROOTFS ==="

# --- Standard Linux directory hierarchy ---
mkdir -p $ROOTFS/{bin,boot,dev,etc,home,lib,lib32,media,mnt,opt,proc,root,run,sbin,srv,sys,tmp,usr,var}
mkdir -p $ROOTFS/usr/{bin,lib,lib32,sbin,include,src}
mkdir -p $ROOTFS/var/{lib,log,mail,spool,run,tmp,cache}
mkdir -p $ROOTFS/etc/{init.d,rcS.d,rc0.d,rc6.d,profile.d,default,skel,systemd,udev}
mkdir -p $ROOTFS/home/user

# --- Create essential device nodes ---
mknod -m 622 $ROOTFS/dev/console c 5 1 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/null c 1 3 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/zero c 1 5 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/tty c 5 0 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/tty0 c 4 0 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/tty1 c 4 1 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/tty2 c 4 2 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/ttyS0 c 4 64 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/ttyS1 c 4 65 2>/dev/null || true
mknod -m 660 $ROOTFS/dev/ttyS2 c 4 66 2>/dev/null || true
mknod -m 600 $ROOTFS/dev/ptmx c 5 2 2>/dev/null || true
mkdir -p $ROOTFS/dev/pts
mknod -m 666 $ROOTFS/dev/random c 1 8 2>/dev/null || true
mknod -m 666 $ROOTFS/dev/urandom c 1 9 2>/dev/null || true
ln -s /proc/self/fd $ROOTFS/dev/fd 2>/dev/null || true
ln -s /proc/self/fd/0 $ROOTFS/dev/stdin 2>/dev/null || true
ln -s /proc/self/fd/1 $ROOTFS/dev/stdout 2>/dev/null || true
ln -s /proc/self/fd/2 $ROOTFS/dev/stderr 2>/dev/null || true

# --- Copy busybox binaries ---
if [ -d $ROOTFS/bin ]; then
    # BusyBox install already populated bin and sbin via make install
    echo "Busybox already installed via make install"
fi

# Symlink busybox applets (busybox --install handles this, but ensure)
if [ -x $ROOTFS/bin/busybox ]; then
    (cd $ROOTFS/bin && ./busybox --install -s . 2>/dev/null || true)
    (cd $ROOTFS/sbin && ./busybox --install -s . 2>/dev/null || true)
fi

# --- Create custom ServerOS commands ---
CMDDIR=$ROOTFS/usr/local/bin
mkdir -p $CMDDIR

# myos-info — system information
cat > $CMDDIR/myos-info << 'EOF'
#!/bin/sh
echo "========================================"
echo "  ServerOS Linux Server"
echo "========================================"
echo "Kernel:  $(uname -r)"
echo "Host:    $(hostname)"
echo "Uptime:  $(uptime | sed 's/.*up //')"
echo "Memory:  $(free -m | grep Mem | awk '{print $2" MB total, " $3" MB used"}')"
echo "CPU:     $(grep 'model name' /proc/cpuinfo | head -1 | cut -d: -f2 | sed 's/^ //')"
echo "Disk:    $(df -h / | tail -1 | awk '{print $2" total, " $3" used, " $4" free"}')"
echo "SSH:     dropbear on port 22"
echo "========================================"
EOF

# hello — welcome message
cat > $CMDDIR/hello << 'EOF'
#!/bin/sh
echo "Welcome to ServerOS Linux Server!"
echo "Type 'myos-info' for system info, 'help' for custom commands."
EOF

# sysinfo — detailed system info
cat > $CMDDIR/sysinfo << 'EOF'
#!/bin/sh
echo "=== ServerOS System Information ==="
echo ""
echo "--- Kernel ---"
uname -a
echo ""
echo "--- CPU ---"
cat /proc/cpuinfo | grep 'model name' | head -1
echo "Cores: $(grep -c 'processor' /proc/cpuinfo)"
echo ""
echo "--- Memory ---"
free -m
echo ""
echo "--- Disk ---"
df -h
echo ""
echo "--- Network ---"
ip addr 2>/dev/null || ifconfig 2>/dev/null || echo "Network tools not available"
echo ""
echo "--- Processes ---"
ps aux | head -15
echo ""
echo "--- Load Average ---"
uptime
EOF

# welcome — motd on login
cat > $CMDDIR/welcome << 'EOF'
#!/bin/sh
cat /etc/motd 2>/dev/null || echo "Welcome to ServerOS Linux Server"
EOF

# list-cmds — list all custom commands
cat > $CMDDIR/list-cmds << 'EOF'
#!/bin/sh
echo "=== ServerOS Custom Commands ==="
echo "myos-info   - Show system information"
echo "sysinfo     - Detailed system info"
echo "hello       - Welcome message"
echo "welcome     - Show motd"
echo "list-cmds   - List this help"
echo "myos-version - Show OS version"
EOF

# myos-version
cat > $CMDDIR/myos-version << 'EOF'
#!/bin/sh
echo "ServerOS Linux Server v1.0.0"
echo "Built: $(date)"
echo "Kernel: $(uname -r)"
EOF

chmod +x $CMDDIR/*

# Make custom commands available in PATH via profile
mkdir -p $ROOTFS/etc/profile.d
cat > $ROOTFS/etc/profile.d/myos.sh << 'EOF'
export PATH="$PATH:/usr/local/bin"
export PS1='\u@\h:\w\$ '
export HISTSIZE=1000
alias ll='ls -laF'
alias la='ls -A'
alias l='ls -CF'
EOF

# --- /etc/passwd ---
cat > $ROOTFS/etc/passwd << 'EOF'
root:x:0:0:root:/root:/bin/sh
user:x:1000:1000:Linux User,,,:/home/user:/bin/sh
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
sync:x:4:65534:sync:/bin:/bin/sync
mail:x:8:8:mail:/var/spool/mail:/usr/sbin/nologin
www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
EOF

# --- /etc/group ---
cat > $ROOTFS/etc/group << 'EOF'
root:x:0:
daemon:x:1:
bin:x:2:
sys:x:3:
adm:x:4:
tty:x:5:
disk:x:6:
lp:x:7:
mail:x:8:
www-data:x:33:
user:x:1000:
nogroup:x:65534:
nobody:x:65534:
EOF

# --- /etc/shadow (locked passwords) ---
cat > $ROOTFS/etc/shadow << 'EOF'
root:!:18000:0:99999:7:::
user:!:18000:0:99999:7:::
daemon:*:18000:0:99999:7:::
bin:*:18000:0:99999:7:::
sys:*:18000:0:99999:7:::
sync:*:18000:0:99999:7:::
mail:*:18000:0:99999:7:::
www-data:*:18000:0:99999:7:::
nobody:*:18000:0:99999:7:::
EOF
chmod 600 $ROOTFS/etc/shadow

# --- /etc/fstab ---
cat > $ROOTFS/etc/fstab << 'EOF'
# <file system> <mount point>   <type>  <options>       <dump>  <pass>
proc            /proc           proc    defaults        0       0
sysfs           /sys            sysfs   defaults        0       0
devpts          /dev/pts        devpts  gid=5,mode=620  0       0
tmpfs           /tmp            tmpfs   defaults        0       0
tmpfs           /run            tmpfs   defaults        0       0
EOF

# --- /etc/inittab (SysV init) ---
cat > $ROOTFS/etc/inittab << 'EOF'
::sysinit:/etc/init.d/rcS
::askfirst:/bin/sh
::ctrlaltdel:/sbin/reboot
::shutdown:/etc/init.d/rcS stop
EOF

# --- /etc/rcS (sysinit script) ---
cat > $ROOTFS/etc/init.d/rcS << 'EOF'
#!/bin/sh
# System initialization script
mount -a
mkdir -p /dev/pts
mount -t devpts devpts /dev/pts
echo "ServerOS Linux Server" > /etc/motd
hostname myos-server
echo "Starting ServerOS Linux..."
# Start dropbear SSH
if [ -x /usr/sbin/dropbear ]; then
    /usr/sbin/dropbear -p 22 &
fi
EOF
chmod +x $ROOTFS/etc/init.d/rcS

# --- /etc/motd ---
cat > $ROOTFS/etc/motd << 'EOF'
 ______   __  ___      _____ ______ _______ _____ 
|  _ \ \ / / / \ \    / / _ \___ /| ____\ ____|  |
| |_) \ V / / _ \ \  / / | | ||_ \|  _| |  _| | |
|  _ < | | / ___ \ \/ /| |_| |__) | |___| |___|_|
|_| \_\|_|/_/   \_\__/ \___/____/|_____|_____|_|

ServerOS Linux Server - A real Linux OS
Type 'myos-info', 'sysinfo', 'hello', or 'list-cmds' to get started.
EOF

# --- /etc/issue ---
cat > $ROOTFS/etc/issue << 'EOF'
ServerOS Linux Server v1.0.0
Kernel \r on an \m (\l)
EOF

# --- /etc/profile ---
cat > $ROOTFS/etc/profile << 'EOF'
# /etc/profile: system-wide .profile for sh(1)
export PATH="/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export PS1='\u@\h:\w\$ '
export HISTSIZE=1000
export EDITOR=vi
for sh in /etc/profile.d/*.sh; do
    [ -r "$sh" ] && . "$sh"
done
EOF

# --- /root/.bashrc ---
cat > $ROOTFS/root/.bashrc << 'EOF'
# .bashrc for root
alias ll='ls -laF'
alias la='ls -A'
alias l='ls -CF'
alias myos-info='myos-info'
EOF

# --- /home/user/.bashrc ---
cat > $ROOTFS/home/user/.bashrc << 'EOF'
# .bashrc for user
alias ll='ls -laF'
alias la='ls -A'
alias l='ls -CF'
EOF

# --- Set root password (locked by default) ---
chmod 755 $ROOTFS/root
chmod 755 $ROOTFS/home/user
chown -R 0:0 $ROOTFS/root $ROOTFS/home/user 2>/dev/null || true

# --- Create /etc/shells ---
cat > $ROOTFS/etc/shells << 'EOF'
/bin/sh
/bin/ash
EOF

# --- /etc/hosts ---
cat > $ROOTFS/etc/hosts << 'EOF'
127.0.0.1   localhost
::1         localhost
127.0.0.1   myos-server
EOF

# --- /etc/resolv.conf ---
cat > $ROOTFS/etc/resolv.conf << 'EOF'
nameserver 8.8.8.8
nameserver 8.8.4.4
EOF

# --- /etc/hostname ---
echo "myos-server" > $ROOTFS/etc/hostname

# --- /etc/networks ---
cat > $ROOTFS/etc/networks << 'EOF'
default 0.0.0.0
loopback 127.0.0.0
EOF

# --- /etc/services ---
cat > $ROOTFS/etc/services << 'EOF'
ssh             22/tcp
ssh             22/udp
http            80/tcp
https           443/tcp
EOF

echo "=== Rootfs complete ==="
