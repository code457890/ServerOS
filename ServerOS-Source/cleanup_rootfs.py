import os, shutil, subprocess

rootfs = '/home/fredd/ubuntu-rootfs'

# Clean apt cache
apt_cache = os.path.join(rootfs, 'var/cache/apt/archives')
if os.path.exists(apt_cache):
    for f in os.listdir(apt_cache):
        fp = os.path.join(apt_cache, f)
        if os.path.isfile(fp):
            os.remove(fp)
        elif os.path.isdir(fp):
            shutil.rmtree(fp, ignore_errors=True)

apt_lists = os.path.join(rootfs, 'var/lib/apt/lists')
if os.path.exists(apt_lists):
    for f in os.listdir(apt_lists):
        fp = os.path.join(apt_lists, f)
        if os.path.isfile(fp):
            os.remove(fp)

# Remove docs
doc_dir = os.path.join(rootfs, 'usr/share/doc')
if os.path.exists(doc_dir):
    for f in os.listdir(doc_dir):
        fp = os.path.join(doc_dir, f)
        if os.path.isdir(fp):
            shutil.rmtree(fp, ignore_errors=True)
        else:
            os.remove(fp)

# Remove man pages
man_dir = os.path.join(rootfs, 'usr/share/man')
if os.path.exists(man_dir):
    for f in os.listdir(man_dir):
        fp = os.path.join(man_dir, f)
        if os.path.isdir(fp):
            shutil.rmtree(fp, ignore_errors=True)
        else:
            os.remove(fp)

# Remove locale files (keep en_US and en)
locale_dir = os.path.join(rootfs, 'usr/share/locale')
if os.path.exists(locale_dir):
    for f in os.listdir(locale_dir):
        if not f.startswith('en'):
            fp = os.path.join(locale_dir, f)
            if os.path.isdir(fp):
                shutil.rmtree(fp, ignore_errors=True)
            else:
                os.remove(fp)

print('done')
# Check size
result = subprocess.run(['du', '-sh', rootfs], capture_output=True, text=True)
print(result.stdout.strip())
