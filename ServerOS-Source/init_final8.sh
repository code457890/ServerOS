#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

echo "=== ServerOS ==="

mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

# Load storage drivers
modprobe nvme 2>/dev/null
modprobe ahci 2>/dev/null
modprobe sd_mod 2>/dev/null
modprobe sr_mod 2>/dev/null
modprobe usb_storage 2>/dev/null
modprobe xhci_hcd 2>/dev/null
modprobe ehci_hcd 2>/dev/null
modprobe uhci_hcd 2>/dev/null
modprobe mptspi 2>/dev/null
modprobe mpt3sas 2>/dev/null
modprobe vmw_pvscsi 2>/dev/null
modprobe megaraid_sas 2>/dev/null
modprobe hpsa 2>/dev/null
modprobe aacraid 2>/dev/null
modprobe BusLogic 2>/dev/null
modprobe virtio_blk 2>/dev/null
modprobe virtio_scsi 2>/dev/null
modprobe overlay 2>/dev/null

# Load network drivers
modprobe e1000 2>/dev/null
modprobe e1000e 2>/dev/null
modprobe r8169 2>/dev/null
modprobe vmxnet3 2>/dev/null
modprobe virtio_net 2>/dev/null
modprobe iwlwifi 2>/dev/null
modprobe realtek 2>/dev/null
modprobe igb 2>/dev/null
modprobe ixgbe 2>/dev/null

# Configure network with DHCP using busybox udhcpc
echo "Configuring network..."
for iface in $(ls /sys/class/net/ 2>/dev/null); do
    [ "$iface" = "lo" ] && continue
    ip link set $iface up 2>/dev/null
done
for iface in $(ls /sys/class/net/ 2>/dev/null); do
    [ "$iface" = "lo" ] && continue
    udhcpc -i $iface -q 2>/dev/null &
done
sleep 3

echo "Mounting root filesystem from initramfs..."
mkdir -p /newroot
if [ ! -b /dev/loop0 ]; then
    mknod /dev/loop0 b 7 0 2>/dev/null
fi
losetup /dev/loop0 /rootfs.squashfs 2>&1
mount -t squashfs /dev/loop0 /newroot 2>&1

if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed! Dropping to shell..."
    exec /bin/sh
fi

echo "Setting up writable overlay..."
mkdir -p /tmp/overlay/upper /tmp/overlay/work
mount -t tmpfs tmpfs /tmp/overlay
mkdir -p /tmp/overlay/upper /tmp/overlay/work
mkdir -p /newroot_rw
mount -t overlay overlay -o lowerdir=/newroot,upperdir=/tmp/overlay/upper,workdir=/tmp/overlay/work /newroot_rw 2>&1

if [ ! -x /newroot_rw/usr/bin/bash ]; then
    echo "Overlay failed, using read-only root..."
    mkdir -p /newroot_rw
    mount --bind /newroot /newroot_rw
fi

mkdir -p /newroot_rw/proc /newroot_rw/sys /newroot_rw/dev
mount --move /proc /newroot_rw/proc
mount --move /sys /newroot_rw/sys
mount --move /dev /newroot_rw/dev

echo "Setting up DNS..."
echo "nameserver 8.8.8.8" > /newroot_rw/etc/resolv.conf
echo "nameserver 8.8.4.4" >> /newroot_rw/etc/resolv.conf

echo "Root filesystem mounted!"

echo "Switching root..."
exec switch_root /newroot_rw /init 2>/dev/null || exec switch_root /newroot_rw /sbin/init 2>/dev/null || exec /bin/sh