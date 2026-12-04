data = open("/boot/initrd.img-6.8.0-124-generic", "rb").read()
idx = data.find(b"TRAILER!!!")
print("First trailer at:", idx)
idx2 = data.find(b"070701", idx + 10)
print("Next archive start at:", idx2)
if idx2 > 0:
    open("/tmp/initramfs_part2.cpio", "wb").write(data[idx2:])
    print("Written part2, size:", len(data[idx2:]))
" path="C:\Users\fredd\myos\find_initramfs.py