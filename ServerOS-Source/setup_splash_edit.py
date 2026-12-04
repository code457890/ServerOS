import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create edit command
edit_cmd = '''#!/bin/sh
# ServerOS editor - wraps vim
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
vim "$1"
'''
edit_path = os.path.join(rootfs, 'usr/local/bin/edit')
os.makedirs(os.path.dirname(edit_path), exist_ok=True)
with open(edit_path, 'w') as f:
    f.write(edit_cmd)
os.chmod(edit_path, 0o755)

# Create splash screen
splash = '''clear
echo "========================================"
echo "        ServerOS Linux v1.0"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server"
echo "Type help for available commands"
echo ""
'''
splash_path = os.path.join(rootfs, 'etc/profile.d/splash.sh')
os.makedirs(os.path.dirname(splash_path), exist_ok=True)
with open(splash_path, 'w') as f:
    f.write(splash)
os.chmod(splash_path, 0o644)

# Also update PS1
profile = os.path.join(rootfs, 'etc/profile')
s = open(profile).read()
# Remove old PS1 settings
import re
s = re.sub(r"export PS1=.*", "export PS1='Server$ '", s)
open(profile, 'w').write(s)

# Update profile.d/myos.sh (or serveros.sh)
for pd_file in ['myos.sh', 'serveros.sh']:
    pd_path = os.path.join(rootfs, 'etc/profile.d', pd_file)
    if os.path.exists(pd_path):
        s = open(pd_path).read()
        s = s.replace("export PS1='root# '", "export PS1='Server$ '")
        s = s.replace("export PS1='Server# '", "export PS1='Server$ '")
        s = s.replace("export PS1='LSOS# '", "export PS1='Server$ '")
        open(pd_path, 'w').write(s)

print('done')
print('edit command:')
print(open(edit_path).read())
print('splash:')
print(open(splash_path).read())
print('PS1 in profile.d:')
for f in os.listdir(os.path.join(rootfs, 'etc/profile.d')):
    if f.endswith('.sh'):
        content = open(os.path.join(rootfs, 'etc/profile.d', f)).read()
        if 'PS1' in content:
            print(f, ':', [l for l in content.split('\n') if 'PS1' in l])
