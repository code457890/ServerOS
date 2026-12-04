p = '/mnt/c/Users/fredd/myos/Makefile'
s = open(p).read()
s = s.replace('\t$(AS) $(ASFLAGS) src/boot.asm -o build/boot.o', '\tas --32 src/boot.s -o build/boot.o')
open(p, 'w').write(s)
print('done')
print([l for l in s.split('\n') if 'boot' in l.lower()])
