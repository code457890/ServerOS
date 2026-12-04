import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create /dev/input directory
os.makedirs(os.path.join(rootfs, 'dev', 'input'), exist_ok=True)

# Create a minimal Xorg config using vesa driver (more reliable in VMs)
xorg_conf_dir = os.path.join(rootfs, 'etc', 'X11', 'xorg.conf.d')
os.makedirs(xorg_conf_dir, exist_ok=True)

# Remove old configs
for f in os.listdir(xorg_conf_dir):
    os.remove(os.path.join(xorg_conf_dir, f))

# Display config using vesa driver
display_conf = '''Section "Device"
    Identifier "VESA"
    Driver "vesa"
EndSection

Section "Screen"
    Identifier "Screen0"
    Device "VESA"
    DefaultDepth 24
    SubSection "Display"
        Depth 24
        Modes "1024x768" "800x600" "640x480"
    EndSubSection
EndSection

Section "ServerLayout"
    Identifier "Layout0"
    Screen 0 "Screen0" 0 0
EndSection
'''
with open(os.path.join(xorg_conf_dir, '10-display.conf'), 'w') as f:
    f.write(display_conf)

# Mouse/keyboard config using evdev
input_conf = '''Section "InputClass"
    Identifier "libinput pointer"
    MatchIsPointer "on"
    Driver "libinput"
EndSection

Section "InputClass"
    Identifier "libinput keyboard"
    MatchIsKeyboard "on"
    Driver "libinput"
EndSection
'''
with open(os.path.join(xorg_conf_dir, '20-input.conf'), 'w') as f:
    f.write(input_conf)

# .xinitrc
root_dir = os.path.join(rootfs, 'root')
os.makedirs(root_dir, exist_ok=True)
with open(os.path.join(root_dir, '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')
os.chmod(os.path.join(root_dir, '.xinitrc'), 0o755)

# xinitrc fallback
xinit_dir = os.path.join(rootfs, 'etc', 'X11', 'xinit')
os.makedirs(xinit_dir, exist_ok=True)
with open(os.path.join(xinit_dir, 'xinitrc'), 'w') as f:
    f.write('#!/bin/sh\nexec openbox-session\n')
os.chmod(os.path.join(xinit_dir, 'xinitrc'), 0o755)

# /init - start X11 with proper timing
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

# Start X11 with openbox
if [ -x /usr/bin/startx ]; then
    startx > /tmp/xorg.log 2>&1 &
fi

exec /bin/bash -l
'''
with open(os.path.join(rootfs, 'init'), 'w') as f:
    f.write(init_content)
os.chmod(os.path.join(rootfs, 'init'), 0o755)

print('done')
print('Created Xorg config with vesa driver + libinput')
print('Updated .xinitrc and /init')
