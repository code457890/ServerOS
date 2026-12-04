import os
rootfs = '/home/fredd/ubuntu-rootfs'

# Create /dev/input directory
os.makedirs(os.path.join(rootfs, 'dev', 'input'), exist_ok=True)

# Create an Xorg config for mouse/keyboard
xorg_conf = os.path.join(rootfs, 'etc', 'X11', 'xorg.conf.d')
os.makedirs(xorg_conf, exist_ok=True)

# Mouse config
mouse_conf = '''Section "InputClass"
    Identifier "Mouse"
    MatchIsPointer "yes"
    Driver "libinput"
EndSection
'''
with open(os.path.join(xorg_conf, '10-mouse.conf'), 'w') as f:
    f.write(mouse_conf)

# Keyboard config
kbd_conf = '''Section "InputClass"
    Identifier "Keyboard"
    MatchIsKeyboard "yes"
    Driver "libinput"
EndSection
'''
with open(os.path.join(xorg_conf, '10-keyboard.conf'), 'w') as f:
    f.write(kbd_conf)

print('done')
print('Created /dev/input and Xorg configs')
