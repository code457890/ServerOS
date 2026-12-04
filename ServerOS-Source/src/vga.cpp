#include "vga.h"

namespace {
    const uint32_t VGA_WIDTH = 80;
    const uint32_t VGA_HEIGHT = 25;
    volatile uint16_t* const VGA_BUFFER = reinterpret_cast<volatile uint16_t*>(0xB8000);

    uint32_t cursor_x = 0;
    uint32_t cursor_y = 0;
    uint8_t color = 0x0F; // white on black

    inline uint8_t make_color(vga::Color fg, vga::Color bg) {
        return (uint8_t)(fg | (bg << 4));
    }

    void update_cursor() {
        uint16_t pos = (uint16_t)(cursor_y * VGA_WIDTH + cursor_x);
        // VGA cursor registers
        __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x0F), "Nd"((uint16_t)0x3D4));
        __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)(pos & 0xFF)), "Nd"((uint16_t)0x3D5));
        __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x0E), "Nd"((uint16_t)0x3D4));
        __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)((pos >> 8) & 0xFF)), "Nd"((uint16_t)0x3D5));
    }

    void scroll() {
        for (uint32_t y = 1; y < VGA_HEIGHT; y++) {
            for (uint32_t x = 0; x < VGA_WIDTH; x++) {
                VGA_BUFFER[(y-1)*VGA_WIDTH + x] = VGA_BUFFER[y*VGA_WIDTH + x];
            }
        }
        for (uint32_t x = 0; x < VGA_WIDTH; x++) {
            VGA_BUFFER[(VGA_HEIGHT-1)*VGA_WIDTH + x] = (uint16_t)(' ' | (color << 8));
        }
        cursor_y = VGA_HEIGHT - 1;
    }
}

namespace vga {
    void init() {
        clear();
    }

    void clear() {
        for (uint32_t y = 0; y < VGA_HEIGHT; y++)
            for (uint32_t x = 0; x < VGA_WIDTH; x++)
                VGA_BUFFER[y*VGA_WIDTH + x] = (uint16_t)(' ' | (0x0F << 8));
        cursor_x = 0;
        cursor_y = 0;
        update_cursor();
    }

    void setCursor(uint8_t x, uint8_t y) {
        cursor_x = x;
        cursor_y = y;
        update_cursor();
    }

    void putc(char c, Color fg, Color bg) {
        color = make_color(fg, bg);
        if (c == '\n') {
            cursor_x = 0;
            cursor_y++;
        } else if (c == '\r') {
            cursor_x = 0;
        } else if (c == '\t') {
            cursor_x = (cursor_x + 8) & ~7;
        } else if (c == '\b') {
            if (cursor_x > 0) cursor_x--;
        } else {
            VGA_BUFFER[cursor_y*VGA_WIDTH + cursor_x] = (uint16_t)(c | (color << 8));
            cursor_x++;
        }
        if (cursor_x >= VGA_WIDTH) { cursor_x = 0; cursor_y++; }
        if (cursor_y >= VGA_HEIGHT) scroll();
        update_cursor();
    }

    void print(const char* s, Color fg, Color bg) {
        color = make_color(fg, bg);
        while (*s) putc(*s++, fg, bg);
    }

    void printHex(uint32_t v) {
        const char* hex = "0123456789ABCDEF";
        print("0x");
        for (int i = 7; i >= 0; i--) {
            putc(hex[(v >> (i*4)) & 0xF]);
        }
    }
}
