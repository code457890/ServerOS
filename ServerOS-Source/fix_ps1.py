with open("/home/fredd/ubuntu-rootfs/init", "r") as f:
    content = f.read()
content = content.replace("export PS1='Server$ '", "export PS1='Server# '")
with open("/home/fredd/ubuntu-rootfs/init", "w") as f:
    f.write(content)
print(content)
" path="C:\Users\fredd\myos\fix_ps1.py