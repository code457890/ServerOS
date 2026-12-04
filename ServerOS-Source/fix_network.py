content = """# Network interfaces
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet dhcp
"""
open('/home/fredd/myos-rootfs/etc/network/interfaces', 'w').write(content)

script = """#!/bin/sh
# udhcpc default script
case "$1" in
    bound|renew)
        ifconfig $interface $ip netmask $subnet
        if [ -n "$router" ]; then
            route add default gw $router dev $interface
        fi
        if [ -n "$dns" ]; then
            echo "nameserver $dns" > /etc/resolv.conf
        fi
        ;;
    deconfig)
        ifconfig $interface 0.0.0.0
        ;;
esac
"""
import os
os.makedirs('/home/fredd/myos-rootfs/usr/share/udhcpc', exist_ok=True)
open('/home/fredd/myos-rootfs/usr/share/udhcpc/default.script', 'w').write(script)
os.chmod('/home/fredd/myos-rootfs/usr/share/udhcpc/default.script', 0o755)
print('done')
print(open('/home/fredd/myos-rootfs/etc/network/interfaces').read())
