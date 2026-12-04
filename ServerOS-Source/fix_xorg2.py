import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create /dev/input directory
os.makedirs(os.path.join(rootfs, 'dev', 'input'), exist_ok=True)

# Create Xorg config directory
xorg_conf = os.path.join(rootfs, 'etc', 'X11', 'xorg.conf.d')
os.makedirs(xorg_conf, exist_ok=True)

# VMware display config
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
'''
with open(os.path.join(xorg_conf, '10-display.conf'), 'w') as f:
    f.write(display_conf)

# Mouse/keyboard config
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
with open(os.path.join(xorg_conf, '20-input.conf'), 'w') as f:
    f.write(input_conf)

print('done')
print('Created /dev/input and Xorg configs')
