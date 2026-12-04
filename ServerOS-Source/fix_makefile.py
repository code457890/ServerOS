import re
p = '/mnt/c/Users/fredd/myos/Makefile'
s = open(p).read()
s = s.replace('KERNEL_DIR := build/linux-$(KVER)', 'KERNEL_DIR := /home/fredd/myos-kernel-6.8.0')
open(p, 'w').write(s)
print('done')
