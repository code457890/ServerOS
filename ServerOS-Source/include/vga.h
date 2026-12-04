#ifndef VGA_H
#define VGA_H

#include <stdint.h>
#include <stddef.h>

namespace vga {
    enum Color {
        BLACK = 0, BLUE, GREEN, CYAN, RED, MAGENTA, BROWN, LIGHT_GREY,
        DARK_GREY, LIGHT_BLUE, LIGHT_GREEN, LIGHT_CYAN, LIGHT_RED,
        LIGHT_MAGENTA, YELLOW, WHITE
    };

    void init();
    void clear();
    void putc(char c, Color fg = WHITE, Color bg = BLACK);
    void print(const char* s, Color fg = WHITE, Color bg = BLACK);
    void printHex(uint32_t v);
    void setCursor(uint8_t x, uint8_t y);
}

#endif
