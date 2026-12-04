import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create /dev/input directory
os.makedirs(os.path.join(rootfs, 'dev', 'input'), exist_ok=True)

# Create Xorg config for VMware
xorg_conf = os.path.join(rootfs, 'etc', 'X11', 'xorg.conf.d')
os.makedirs(xorg_conf, exist_ok=True)

# Display config for VMware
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
        Modes "1024x768" "800x600" "640x480"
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
    Option "Protocol" "auto"
    Option "Device" "/dev/input/mice"
    Option "ZAxisMapping" "4 5 6 7"
EndSection

Section "InputDevice"
    Identifier "Keyboard0"
    Driver "kbd"
EndSection
'''
with open(os.path.join(xorg_conf, '10-display.conf'), 'w') as f:
    f.write(display_conf)

# Also create .xinitrc
root_dir = os.path.join(rootfs, 'root')
os.makedirs(root_dir, exist_ok=True)
with open(os.path.join(root_dir, '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')
os.chmod(os.path.join(root_dir, '.xinitrc'), 0o755)

# Create /etc/X11/xinit/xinitrc
xinit_dir = os.path.join(rootfs, 'etc', 'X11', 'xinit')
os.makedirs(xinit_dir, exist_ok=True)
with open(os.path.join(xinit_dir, 'xinitrc'), 'w') as f:
    f.write('#!/bin/sh\nexec openbox-session\n')
os.chmod(os.path.join(xinit_dir, 'xinitrc'), 0o755)

print('done')
print('Created Xorg config for VMware with mouse/keyboard')
