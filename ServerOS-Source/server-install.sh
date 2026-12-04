#!/bin/bash
# ServerOS Installer
# Usage: server-install [device]
# Example: server-install /dev/sda
# If no device specified, auto-detects or lists available disks

set -e

# Auto-detect device if not specified
if [ -z "$1" ]; then
    # Find first available disk
    for dev in /dev/sda /dev/nvme0n1 /dev/vda /dev/hda /dev/xvda; do
        if [ -b "$dev" ]; then
            DEVICE="$dev"
            break
        fi
    done
    
    # If no disk found, list available block devices
    if [ -z "$DEVICE" ]; then
        echo "No disk found! Available block devices:"
        lsblk 2>/dev/null || for d in /dev/*; do [ -b "$d" ] && echo "  $d"; done
        echo ""
        echo "In VMware, add a virtual disk:"
        echo "  VM Settings -> Add -> Hard Disk -> Create new virtual disk"
        echo "Then reboot and run server-install again."
        exit 1
    fi
else
    DEVICE="$1"
fi

if [ ! -b "$DEVICE" ]; then
    echo "Device $DEVICE not found!"
    echo "Available block devices:"
    lsblk 2>/dev/null || for d in /dev/*; do [ -b "$d" ] && echo "  $d"; done
    echo ""
    echo "In VMware, add a virtual disk:"
    echo "  VM Settings -> Add -> Hard Disk -> Create new virtual disk"
    exit 1
fi

echo "==================================="
echo "  ServerOS Linux Installer"
echo "==================================="
echo ""
echo "Target device: $DEVICE"
echo "WARNING: This will ERASE all data on $DEVICE!"
echo ""
read -p "Continue? (yes/no): " confirm
if [ "$confirm" != "yes" ]; then
    echo "Aborted."
    exit 1
fi

echo ""
echo "Partitioning $DEVICE..."

parted -s $DEVICE mklabel msdos
parted -s $DEVICE mkpart primary ext4 1MiB 512MiB
parted -s $DEVICE mkpart primary ext4 512MiB 100%
parted -s $DEVICE set 1 boot on

echo "Formatting partitions..."
mkfs.ext4 -L boot ${DEVICE}1
mkfs.ext4 -L root ${DEVICE}2

echo "Mounting..."
mkdir -p /mnt/target
mount ${DEVICE}2 /mnt/target
mkdir -p /mnt/target/boot
mount ${DEVICE}1 /mnt/target/boot

echo "Copying rootfs..."
cp -a / /mnt/target/ 2>/dev/null || true
rm -rf /mnt/target/proc /mnt/target/sys /mnt/target/dev /mnt/target/tmp /mnt/target/run /mnt/target/mnt /mnt/target/media
mkdir -p /mnt/target/proc /mnt/target/sys /mnt/target/dev /mnt/target/tmp /mnt/target/run /mnt/target/mnt /mnt/target/media

echo "Installing bootloader..."
grub-install --target=i386-pc --boot-directory=/mnt/target/boot $DEVICE 2>/dev/null || echo "GRUB install failed - manual setup needed"

cat > /mnt/target/etc/fstab << FSTAB
${DEVICE}2 / ext4 defaults 0 1
${DEVICE}1 /boot ext4 defaults 0 2
proc /proc proc defaults 0 0
sysfs /sys sysfs defaults 0 0
devpts /dev/pts devpts gid=5,mode=620 0 0
tmpfs /tmp tmpfs defaults 0 0
tmpfs /run tmpfs defaults 0 0
FSTAB

echo ""
echo "Installation complete!"
echo "Reboot and remove the CD to boot from disk."
echo ""
read -p "Reboot now? (yes/no): " reboot
if [ "$reboot" = "yes" ]; then
    reboot
fi