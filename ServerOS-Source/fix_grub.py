p = '/mnt/c/Users/fredd/myos/Makefile'
s = open(p).read()
old = "printf 'set timeout=0\\nset default=0\\nmenuentry \"ServerOS\" {\\n  multiboot /boot/ServerOS.bin\\n  boot\\n}\\n'"
new = "printf 'set timeout=0\\nset default=0\\nset gfxpayload=800x600x32\\nmenuentry \"ServerOS\" {\\n  multiboot /boot/ServerOS.bin\\n  boot\\n}\\n'"
assert old in s, "old not found"
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
