p = '/mnt/c/Users/fredd/myos/Makefile'
s = open(p).read()
old = """kernel:
	rm -rf $(KERNEL_DIR)
	mkdir -p build
	tar xf /usr/src/linux-source-$(KVER).tar.bz2 -C build
	mv build/linux-source-$(KVER) $(KERNEL_DIR) 2>/dev/null || true"""
new = """kernel:
	rm -rf $(KERNEL_DIR)
	mkdir -p /home/fredd
	tar xf /usr/src/linux-source-$(KVER).tar.bz2 -C /home/fredd
	mv /home/fredd/linux-source-$(KVER) $(KERNEL_DIR) 2>/dev/null || true"""
assert old in s, "old block not found"
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
