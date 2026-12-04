#include "vbe.h"
#include "gfx.h"
#include "mouse.h"
#include "window.h"
#include "font.h"
#include "io.h"

extern "C" {
    void kernel_main();
    extern unsigned int mboot_ptr;
}

// Serial debug output
static void serial_init() {
    outb(0x3F8 + 1, 0x00); // Disable interrupts
    outb(0x3F8 + 3, 0x80); // Enable DLAB
    outb(0x3F8 + 0, 0x03); // Set baud rate to 38400 (divisor 3)
    outb(0x3F8 + 1, 0x00);
    outb(0x3F8 + 3, 0x03); // 8 bits, no parity, 1 stop bit
    outb(0x3F8 + 2, 0xC7); // Enable FIFO
    outb(0x3F8 + 4, 0x0B); // Enable RTS/DSR
}

static void serial_putc(char c) {
    while (!(inb(0x3F8 + 5) & 0x20)) {}
    outb(0x3F8, c);
}

static void serial_print(const char* s) {
    while (*s) serial_putc(*s++);
}

static void serial_print_hex(uint32_t v) {
    const char* hex = "0123456789ABCDEF";
    serial_print("0x");
    for (int i = 7; i >= 0; i--) {
        serial_putc(hex[(v >> (i * 4)) & 0xF]);
    }
}

static int strcmp(const char* a, const char* b) {
    while (*a && *a == *b) { a++; b++; }
    return (unsigned char)*a - (unsigned char)*b;
}

// Mouse cursor bitmap (12x16 arrow)
static const uint8_t cursor_bitmap[16][12] = {
    {1,0,0,0,0,0,0,0,0,0,0,0},
    {1,1,0,0,0,0,0,0,0,0,0,0},
    {1,2,1,0,0,0,0,0,0,0,0,0},
    {1,2,2,1,0,0,0,0,0,0,0,0},
    {1,2,2,2,1,0,0,0,0,0,0,0},
    {1,2,2,2,2,1,0,0,0,0,0,0},
    {1,2,2,2,2,2,1,0,0,0,0,0},
    {1,2,2,2,2,2,2,1,0,0,0,0},
    {1,2,2,2,2,2,2,2,1,0,0,0},
    {1,2,2,2,2,2,1,1,1,0,0,0},
    {1,2,2,1,2,2,1,0,0,0,0,0},
    {1,2,1,0,1,2,2,1,0,0,0,0},
    {1,1,0,0,1,2,2,1,0,0,0,0},
    {1,0,0,0,0,1,2,2,1,0,0,0},
    {0,0,0,0,0,1,2,2,1,0,0,0},
    {0,0,0,0,0,0,1,1,0,0,0,0},
};

static void drawCursor(int x, int y) {
    for (int row = 0; row < 16; row++) {
        for (int col = 0; col < 12; col++) {
            uint8_t v = cursor_bitmap[row][col];
            if (v == 0) continue;
            Color c;
            if (v == 1) c = Color{0, 0, 0};
            else c = Color{255, 255, 255};
            gfx::putpixel(x + col, y + row, c);
        }
    }
}

static Window progman;

void kernel_main() {
    serial_init();
    serial_print("ServerOS kernel starting...\\n");
    serial_print("mboot_ptr = ");
    serial_print_hex(mboot_ptr);
    serial_print("\\n");
    
    // Initialize VBE from GRUB multiboot info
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
    }
    
    serial_print("VBE OK, initializing GUI...\\n");
    
    wm::init();
    
    progman.x = 40;
    progman.y = 20;
    progman.w = 420;
    progman.h = 320;
    progman.title = "Program Manager";
    progman.active = true;
    progman.minimized = false;
    progman.maximized = false;
    wm::addWindow(&progman);
    
    mouse::init();
    serial_print("Mouse initialized.\\n");
    
    bool was_clicked = false;
    while (true) {
        mouse::update();
        
        bool clicked = mouse::left_btn && !was_clicked;
        was_clicked = mouse::left_btn;
        
        wm::handleMouse(mouse::cursor_x, mouse::cursor_y, clicked);
        
        wm::drawAllWindows();
        
        if (!progman.minimized) {
            gfx::print("Welcome to ServerOS!", progman.content_x + 10, progman.content_y + 10, Color{0,0,0}, Color{255,255,255});
            gfx::print("A Windows 3.1 style desktop.", progman.content_x + 10, progman.content_y + 25, Color{0,0,0}, Color{255,255,255});
            gfx::print("Move mouse and click to interact.", progman.content_x + 10, progman.content_y + 40, Color{0,0,0}, Color{255,255,255});
        }
        
        drawCursor(mouse::cursor_x, mouse::cursor_y);
        
        __asm__ volatile ("hlt");
    }
}
