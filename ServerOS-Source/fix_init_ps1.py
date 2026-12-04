p = '/home/fredd/ubuntu-rootfs/init'
s = open(p).read()
s = s.replace("export PS1='Server# '", "export PS1='root# '")
open(p, 'w').write(s)
print('done')
print(open(p).read())
