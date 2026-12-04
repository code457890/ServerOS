p = '/mnt/c/Users/fredd/myos/src/kernel.cpp'
s = open(p).read()
old = '''    // Initialize VBE from GRUB multiboot info
    vbe_init(mboot_ptr);
    
    if (video.width == 0 || video.height == 0) {
        // Fallback: hang (no graphics)
        while (true) { __asm__ volatile ("hlt"); }
    }'''
new = '''    // Initialize VBE from GRUB multiboot info
    vbe_init(mboot_ptr);
    
    if (video.width == 0 || video.height == 0) {
        // Fallback: VGA text mode
        // Just hang for now - VBE should be available via GRUB gfxpayload
        while (true) { __asm__ volatile ("hlt"); }
    }'''
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
