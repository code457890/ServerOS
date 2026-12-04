import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create /dev/input directory
os.makedirs(os.path.join(rootfs, 'dev', 'input'), exist_ok=True)

# Create a startup script that runs Xorg + Openbox
startup_script = '''#!/bin/sh
export HOME=/root
export DISPLAY=:0
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin

# Kill any existing X
killall Xorg 2>/dev/null
sleep 1

# Start Xorg in background
/usr/bin/Xorg :0 vt7 -novtswitch &
XORG_PID=$!
sleep 3

# Check if Xorg is running
if kill -0 $XORG_PID 2>/dev/null; then
    DISPLAY=:0 /usr/bin/openbox &
    echo "X11 + Openbox started"
else
    echo "Xorg failed to start"
fi
'''
startup_path = os.path.join(rootfs, 'usr', 'local', 'bin', 'start-gui.sh')
os.makedirs(os.path.dirname(startup_path), exist_ok=True)
with open(startup_path, 'w') as f:
    f.write(startup_script)
os.chmod(startup_path, 0o755)

# Update /init to use the startup script
init_content = '''#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export HOME=/root
export USER=root
export DISPLAY=:0
export PS1='Server# '
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export TERM=linux

# Start X11 + Openbox
if [ -x /usr/local/bin/start-gui.sh ]; then
    /usr/local/bin/start-gui.sh
fi

exec /bin/bash -l
'''
with open(os.path.join(rootfs, 'init'), 'w') as f:
    f.write(init_content)
os.chmod(os.path.join(rootfs, 'init'), 0o755)

# Create .xinitrc
root_dir = os.path.join(rootfs, 'root')
os.makedirs(root_dir, exist_ok=True)
with open(os.path.join(root_dir, '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')
os.chmod(os.path.join(root_dir, '.xinitrc'), 0o755)

# Create Xorg config for VMware with explicit mouse device
xorg_conf = os.path.join(rootfs, 'etc', 'X11', 'xorg.conf.d')
os.makedirs(xorg_conf, exist_ok=True)

display_conf = '''Section "Device"
    Identifier "VMware SVGA"
    Driver "vmware"
EndSection

Section "Screen"
    Identifier "Screen0"
    Device "VMware SVGA"
    DefaultDepth 24
    SubSection "Display"
        Depth 24
        Modes "1024x768" "800x600"
    EndSubSection
EndSection

Section "ServerLayout"
    Identifier "Layout0"
    Screen 0 "Screen0" 0 0
    InputDevice "Mouse0" "CorePointer"
    InputDevice "Keyboard0" "CoreKeyboard"
EndSection

Section "InputDevice"
    Identifier "Mouse0"
    Driver "mouse"
    Option "Protocol" "IMPS/2"
    Option "Device" "/dev/input/mice"
    Option "ZAxisMapping" "4 5"
    Option "Buttons" "5"
EndSection

Section "InputDevice"
    Identifier "Keyboard0"
    Driver "kbd"
EndSection
'''
with open(os.path.join(xorg_conf, '10-display.conf'), 'w') as f:
    f.write(display_conf)

print('done')
print('Updated /init, .xinitrc, and Xorg config')
