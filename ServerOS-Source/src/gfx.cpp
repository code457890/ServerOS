#include "gfx.h"
#include "font.h"

namespace gfx {

static inline u32 pack_color(Color c) {
    // Assume 32bpp framebuffer: bytes are B, G, R, X (little-endian)
    return (u32)((u32)c.b | ((u32)c.g << 8) | ((u32)c.r << 16));
}

void putpixel(u16 x, u16 y, Color c) {
    if (!video.fb || x >= video.width || y >= video.height) return;
    if (video.bpp < 24) return; // unsupported depth for now
    u32* px = (u32*)(video.fb + (u32)y * video.pitch + (u32)x * 4);
    *px = pack_color(c);
}

void hline(u16 x1, u16 x2, u16 y, Color c) {
    if (x1 > x2) { u16 t = x1; x1 = x2; x2 = t; }
    if (!video.fb || y >= video.height) return;
    if (x2 >= video.width) x2 = video.width - 1;
    u32 col = pack_color(c);
    for (u16 x = x1; x <= x2; x++) {
        u32* px = (u32*)(video.fb + (u32)y * video.pitch + (u32)x * 4);
        *px = col;
    }
}

void vline(u16 x, u16 y1, u16 y2, Color c) {
    if (y1 > y2) { u16 t = y1; y1 = y2; y2 = t; }
    if (!video.fb || x >= video.width) return;
    if (y2 >= video.height) y2 = video.height - 1;
    u32 col = pack_color(c);
    for (u16 y = y1; y <= y2; y++) {
        u32* px = (u32*)(video.fb + (u32)y * video.pitch + (u32)x * 4);
        *px = col;
    }
}

void rect(u16 x, u16 y, u16 w, u16 h, Color c) {
    hline(x, x + w - 1, y, c);
    hline(x, x + w - 1, y + h - 1, c);
    vline(x, y, y + h - 1, c);
    vline(x + w - 1, y, y + h - 1, c);
}

void fillrect(u16 x, u16 y, u16 w, u16 h, Color c) {
    if (!video.fb) return;
    u32 col = pack_color(c);
    for (u16 yy = y; yy < y + h && yy < video.height; yy++) {
        for (u16 xx = x; xx < x + w && xx < video.width; xx++) {
            u32* px = (u32*)(video.fb + (u32)yy * video.pitch + (u32)xx * 4);
            *px = col;
        }
    }
}

void clear(Color c) {
    if (!video.fb) return;
    fillrect(0, 0, video.width, video.height, c);
}

void putchar(char ch, u16 x, u16 y, Color fg, Color bg) {
    if (!video.fb) return;
    if (ch < 32 || ch > 126) ch = '?';
    const u8* glyph = font8x8[(u8)ch];
    u32 fgc = pack_color(fg);
    u32 bgc = pack_color(bg);
    for (u8 row = 0; row < 8; row++) {
        u8 bits = glyph[row];
        for (u8 col = 0; col < 8; col++) {
            u32 px = (bits & 0x80) ? fgc : bgc;
            u32* p = (u32*)(video.fb + (u32)(y + row) * video.pitch + (u32)(x + col) * 4);
            *p = px;
            bits <<= 1;
        }
    }
}

void print(const char* s, u16 x, u16 y, Color fg, Color bg) {
    u16 cx = x;
    while (*s) {
        if (*s == '\n') { cx = x; y += 10; }
        else {
            putchar(*s, cx, y, fg, bg);
            cx += 8;
        }
        s++;
    }
}

void printu32(u32 v, u16 x, u16 y, Color fg, Color bg) {
    char buf[12];
    int i = 0;
    if (v == 0) { putchar('0', x, y, fg, bg); return; }
    while (v > 0) { buf[i++] = '0' + (v % 10); v /= 10; }
    while (i > 0) { putchar(buf[--i], x, y, fg, bg); x += 8; }
}

} // namespace gfx
