p = '/home/fredd/ubuntu-rootfs/etc/profile.d/splash.sh'
content = '''clear
echo "========================================"
echo "        ServerOS Linux v1.0"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server"
echo "Type help for available commands"
echo ""
'''
import os
os.makedirs(os.path.dirname(p), exist_ok=True)
open(p, 'w').write(content)
os.chmod(p, 0o644)
print('done')
print(open(p).read())
