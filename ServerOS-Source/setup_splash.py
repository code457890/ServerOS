import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create splash screen script
splash = '''clear
echo "  ____                            _     ____   ____ "
echo " / ___|  ___ _ ____   _____ _ __ | |   / ___| / ___|"
echo " \\___ \\ / _ \\ '__\\ \\ / / _ \\ '__| |  | |    \\___ \\"
echo "  ___) |  __/ |   \\ V /  __/ |    |__| |___  ___) |"
echo " |____/ \\___|_|    \\_/ \\___|_|       \\____| |____/ "
echo ""
echo "        ServerOS Linux Server v1.0"
echo "        Type 'help' for available commands"
echo ""
'''
splash_path = os.path.join(rootfs, 'etc/profile.d/splash.sh')
os.makedirs(os.path.dirname(splash_path), exist_ok=True)
with open(splash_path, 'w') as f:
    f.write(splash)
os.chmod(splash_path, 0o644)

# Set PS1
profile = os.path.join(rootfs, 'etc/profile')
s = open(profile).read()
import re
s = re.sub(r"export PS1=.*", "export PS1='Server# '", s)
if "export PS1='Server# '" not in s:
    s += "\nexport PS1='Server# '\n"
open(profile, 'w').write(s)

# Also update profile.d
for pd_file in ['serveros.sh', 'myos.sh']:
    pd_path = os.path.join(rootfs, 'etc/profile.d', pd_file)
    if os.path.exists(pd_path):
        s = open(pd_path).read()
        s = s.replace("export PS1='root# '", "export PS1='Server# '")
        s = s.replace("export PS1='Server$ '", "export PS1='Server# '")
        s = s.replace("export PS1='LSOS# '", "export PS1='Server# '")
        open(pd_path, 'w').write(s)

# Create help command
help_cmd = '''#!/bin/sh
echo "ServerOS Linux - Available Commands:"
echo ""
echo "  help        - Show this help"
echo "  sysinfo     - System information"
echo "  myos-info   - Quick system info"
echo "  ls, cd, pwd - File navigation"
echo "  apt         - Package manager"
echo "  curl, wget  - Download files"
echo "  edit file   - Edit a file"
echo "  ping, ip    - Network tools"
echo ""
'''
help_path = os.path.join(rootfs, 'usr/local/bin/help')
os.makedirs(os.path.dirname(help_path), exist_ok=True)
with open(help_path, 'w') as f:
    f.write(help_cmd)
os.chmod(help_path, 0o755)

# Create edit command (wraps vim/nano)
edit_cmd = '''#!/bin/sh
if [ -z "$1" ]; then
    echo "Usage: edit <filename>"
    exit 1
fi
if command -v nano >/dev/null 2>&1; then
    nano "$1"
elif command -v vim >/dev/null 2>&1; then
    vim "$1"
else
    vi "$1"
fi
'''
edit_path = os.path.join(rootfs, 'usr/local/bin/edit')
with open(edit_path, 'w') as f:
    f.write(edit_cmd)
os.chmod(edit_path, 0o755)

print('done')
print('Splash screen created')
print('PS1 set to Server#')
print('help and edit commands created')
