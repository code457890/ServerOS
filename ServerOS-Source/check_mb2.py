data = open('/mnt/c/Users/fredd/myos/ServerOS.bin', 'rb').read()
import struct
for i in range(0, 8192, 4):
    val = struct.unpack('<I', data[i:i+4])[0]
    if val == 0x1BADB002:
        print('Multiboot magic at offset', i)
        # Check flags
        flags = struct.unpack('<I', data[i+4:i+8])[0]
        print('Flags:', hex(flags))
        break
else:
    print('Multiboot magic NOT found')
