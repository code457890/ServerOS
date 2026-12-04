import re
for path in ["/home/fredd/ubuntu-rootfs/etc/profile", "/home/fredd/ubuntu-rootfs/etc/profile.d/serveros.sh"]:
    with open(path, "r") as f:
        content = f.read()
    content = content.replace("Server$ ", "Server# ")
    with open(path, "w") as f:
        f.write(content)
    print(f"Updated {path}")
" path="C:\Users\fredd\myos\fix_ps1b.py