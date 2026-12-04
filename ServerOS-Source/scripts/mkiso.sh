#!/bin/bash
# mkiso.sh — Build a bootable ISO with GRUB, kernel, and rootfs
set -e

ROOTFS="build/rootfs"
ISO_DIR="build/iso"
ISO_OUT="myos.iso"

# Find kernel
KERNEL=$(find build/linux-6.6.50 -name bzImage 2>/dev/null | head -1)
if [ -z "$KERNEL" ]; then
    echo "ERROR: Kernel not found. Run 'make kernel' first."
    exit 1
fi

echo "=== Building bootable ISO ==="

rm -rf $ISO_DIR
mkdir -p $ISO_DIR/boot/grub

# Copy kernel
cp $KERNEL $ISO_DIR/boot/kernel

# Create an initramfs from rootfs
cd $ROOTFS
find . | cpio -o -H newc | gzip > $ISO_DIR/boot/initramfs.gz
cd -

# GRUB config
cat > $ISO_DIR/boot/grub/grub.cfg << 'GRUBEOF'
set timeout=5
set default=0

menuentry "ServerOS Linux Server" {
    linux /boot/kernel console=ttyS0 console=tty1 root=/dev/ram0 rw init=/init quiet
    initrd /boot/initramfs.gz
}

menuentry "ServerOS Linux Server (verbose)" {
    linux /boot/kernel console=ttyS0 console=tty1 root=/dev/ram0 rw init=/init
    initrd /boot/initramfs.gz
}
GRUBEOF

# Build ISO with grub-mkrescue
grub-mkrescue -o $ISO_OUT $ISO_DIR 2>/dev/null

echo "=== ISO built: $ISO_OUT ==="
echo ""
echo "To run: qemu-system-i386 -cdrom $ISO_OUT -m 512M -serial stdio"
echo "SSH forward: -netdev user,id=net0,hostfwd=tcp::2222-:22"
