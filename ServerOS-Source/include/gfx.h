#ifndef GFX_H
#define GFX_H

#include "vbe.h"

// Basic RGB color
struct Color {
    u8 r, g, b;
};

namespace gfx {

void putpixel(u16 x, u16 y, Color c);
void hline(u16 x1, u16 x2, u16 y, Color c);
void vline(u16 x, u16 y1, u16 y2, Color c);
void rect(u16 x, u16 y, u16 w, u16 h, Color c);
void fillrect(u16 x, u16 y, u16 w, u16 h, Color c);
void clear(Color c);

// Text rendering (8x8 font)
void putchar(char ch, u16 x, u16 y, Color fg, Color bg);
void print(const char* s, u16 x, u16 y, Color fg, Color bg);
void printu32(u32 v, u16 x, u16 y, Color fg, Color bg);

} // namespace gfx

#endif
