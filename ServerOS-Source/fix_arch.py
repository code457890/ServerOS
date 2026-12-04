p = '/mnt/c/Users/fredd/myos/Makefile'
s = open(p).read()
s = s.replace('ARCH := i386', 'ARCH := x86_64')
s = s.replace('--host=i686-linux-gnu', '--host=x86_64-linux-gnu')
open(p, 'w').write(s)
print('done')
# Also update the kernel config to x86_64
print('updated')
