import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create edit command (wraps vim)
edit_cmd = '''#!/bin/sh
# ServerOS editor - wraps vim
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
if command -v vim >/dev/null 2>&1; then
    vim "$1"
else
    vi "$1"
fi
'''
edit_path = os.path.join(rootfs, 'usr/local/bin/edit')
os.makedirs(os.path.dirname(edit_path), exist_ok=True)
with open(edit_path, 'w') as f:
    f.write(edit_cmd)
os.chmod(edit_path, 0o755)

# Create fexplorer command
fexplorer_cmd = open('/mnt/c/Users/fredd/myos/fexplorer.sh').read()
fe_path = os.path.join(rootfs, 'usr/local/bin/fexplorer')
with open(fe_path, 'w') as f:
    f.write(fexplorer_cmd)
os.chmod(fe_path, 0o755)

# Also create 'fe' alias
fe_alias = os.path.join(rootfs, 'usr/local/bin/fe')
os.symlink('fexplorer', fe_alias)

# Update splash screen
splash = '''clear
echo "========================================"
echo "        ServerOS Linux v1.0"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server"
echo "Commands: help, edit, fexplorer, myos-info"
echo ""
'''
splash_path = os.path.join(rootfs, 'etc/profile.d/splash.sh')
os.makedirs(os.path.dirname(splash_path), exist_ok=True)
with open(splash_path, 'w') as f:
    f.write(splash)
os.chmod(splash_path, 0o644)

# Update PS1
profile = os.path.join(rootfs, 'etc/profile')
s = open(profile).read()
import re
s = re.sub(r"export PS1=.*", "export PS1='Server$ '", s)
if "export PS1='Server$ '" not in s:
    s += "\nexport PS1='Server$ '\n"
open(profile, 'w').write(s)

# Update profile.d files
for pd_file in ['serveros.sh', 'myos.sh']:
    pd_path = os.path.join(rootfs, 'etc/profile.d', pd_file)
    if os.path.exists(pd_path):
        s = open(pd_path).read()
        s = s.replace("export PS1='root# '", "export PS1='Server$ '")
        s = s.replace("export PS1='Server# '", "export PS1='Server$ '")
        s = s.replace("export PS1='LSOS# '", "export PS1='Server$ '")
        open(pd_path, 'w').write(s)

# Update help command
help_cmd = '''#!/bin/sh
echo "ServerOS Linux - Available Commands:"
echo ""
echo "  help        - Show this help"
echo "  edit file   - Edit a file (vim)"
echo "  fexplorer   - File explorer"
echo "  fe          - File explorer (alias)"
echo "  myos-info   - System information"
echo "  sysinfo     - Detailed system info"
echo "  ls, cd, pwd - File navigation"
echo "  apt         - Package manager"
echo "  curl, wget  - Download files"
echo "  ping, ip    - Network tools"
echo "  startx      - Start GUI"
echo ""
'''
help_path = os.path.join(rootfs, 'usr/local/bin/help')
os.makedirs(os.path.dirname(help_path), exist_ok=True)
with open(help_path, 'w') as f:
    f.write(help_cmd)
os.chmod(help_path, 0o755)

print('done')
print('Created: edit, fexplorer, fe, help')
print('Updated: splash screen, PS1')
