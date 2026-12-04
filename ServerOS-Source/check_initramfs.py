import gzip, subprocess
# Check initramfs contents
result = subprocess.run(['bash', '-c', 'zcat /tmp/initramfs.gz | cpio -t 2>/dev/null'], capture_output=True, text=True)
lines = result.stdout.strip().split('\n')
print(f'Total entries: {len(lines)}')
print('Has /init:', 'init' in lines)
# Check /init type
result2 = subprocess.run(['bash', '-c', 'zcat /tmp/initramfs.gz | cpio -tv 2>/dev/null | grep " init$"'], capture_output=True, text=True)
print('init entry:', result2.stdout.strip())
