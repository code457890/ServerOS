p = '/mnt/c/Users/fredd/myos/src/kernel.cpp'
s = open(p).read()
old = '''    // Initialize VBE from GRUB multiboot info
    vbe_init(mboot_ptr);
    
    serial_print("video.width = ");
    serial_print_hex(video.width);
    serial_print("\\n");
    serial_print("video.height = ");
    serial_print_hex(video.height);
    serial_print("\\n");
    serial_print("video.fb = ");
    serial_print_hex((uint32_t)video.fb);
    serial_print("\\n");
    
    if (video.width == 0 || video.height == 0) {
        serial_print("ERROR: No VBE framebuffer!\\n");
        // Fall back to VGA text mode
        // Print to VGA text mode
        volatile uint16_t* vga = (volatile uint16_t*)0xB8000;
        const char* msg = "ServerOS: No graphics mode available. VBE init failed.";
        for (int i = 0; msg[i]; i++) {
            vga[i] = (uint16_t)(msg[i] | (0x0C << 8)); // light red on black
        }
        while (true) { __asm__ volatile ("hlt"); }
    }'''
new = '''    // Initialize VBE from GRUB multiboot info
    vbe_init(mboot_ptr);
    
    serial_print("video.width = ");
    serial_print_hex(video.width);
    serial_print("\\n");
    serial_print("video.height = ");
    serial_print_hex(video.height);
    serial_print("\\n");
    serial_print("video.fb = ");
    serial_print_hex((uint32_t)video.fb);
    serial_print("\\n");
    
    if (video.width == 0 || video.height == 0) {
        serial_print("ERROR: No VBE framebuffer! Falling back to text mode.\\n");
        // Fall back to VGA text mode
        volatile uint16_t* vga = (volatile uint16_t*)0xB8000;
        const char* msg = "ServerOS: No graphics. VBE init failed. mboot_ptr=";
        for (int i = 0; msg[i]; i++) {
            vga[i] = (uint16_t)(msg[i] | (0x0E << 8));
        }
        // Print mboot_ptr value
        char hex[12];
        uint32_t v = mboot_ptr;
        const char* h = "0123456789ABCDEF";
        hex[0] = '0'; hex[1] = 'x';
        for (int i = 0; i < 8; i++) hex[2+i] = h[(v >> (28 - i*4)) & 0xF];
        hex[10] = '\\0';
        for (int i = 0; hex[i]; i++) {
            vga[50 + i] = (uint16_t)(hex[i] | (0x0E << 8));
        }
        while (true) { __asm__ volatile ("hlt"); }
    }'''
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
