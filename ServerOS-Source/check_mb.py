data = open('/mnt/c/Users/fredd/myos/ServerOS.bin', 'rb').read()
print('first 4 bytes:', hex(data[0]), hex(data[1]), hex(data[2]), hex(data[3]))
# Check for multiboot magic (0x1BADB002) in first 8KB
import struct
for i in range(0, 8192, 4):
    val = struct.unpack('<I', data[i:i+4])[0]
    if val == 0x1BADB002:
        print('Multiboot magic found at offset', i)
        break
else:
    print('Multiboot magic NOT found in first 8KB')
