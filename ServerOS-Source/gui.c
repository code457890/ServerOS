#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/ioctl.h>
#include <sys/mman.h>
#include <linux/fb.h>
#include <linux/input.h>
#include <string.h>
#include <stdint.h>

static int fb_fd = -1;
static struct fb_var_screeninfo vinfo;
static struct fb_fix_screeninfo finfo;
static char* fb_ptr = NULL;
static int screen_w, screen_h, screen_bpp, screen_stride;

// Colors (32-bit BGRA)
#define RGB(r,g,b) ((uint32_t)((b) | ((g) << 8) | ((r) << 16)))

static void putpixel(int x, int y, uint32_t color) {
    if (x < 0 || y < 0 || x >= screen_w || y >= screen_h) return;
    uint32_t* px = (uint32_t*)(fb_ptr + y * screen_stride + x * 4);
    *px = color;
}

static void fillrect(int x, int y, int w, int h, uint32_t color) {
    for (int yy = y; yy < y + h && yy < screen_h; yy++)
        for (int xx = x; xx < x + w && xx < screen_w; xx++)
            putpixel(xx, yy, color);
}

static void hline(int x1, int x2, int y, uint32_t color) {
    if (x1 > x2) { int t = x1; x1 = x2; x2 = t; }
    for (int x = x1; x <= x2; x++) putpixel(x, y, color);
}

static void vline(int x, int y1, int y2, uint32_t color) {
    if (y1 > y2) { int t = y1; y1 = y2; y2 = t; }
    for (int y = y1; y <= y2; y++) putpixel(x, y, color);
}

static void rect(int x, int y, int w, int h, uint32_t color) {
    hline(x, x + w - 1, y, color);
    hline(x, x + w - 1, y + h - 1, color);
    vline(x, y, y + h - 1, color);
    vline(x + w - 1, y, y + h - 1, color);
}

// 8x8 font (subset)
static const unsigned char font8x8[128][8] = {
    #include "font_data.h"
};

static void drawchar(char ch, int x, int y, uint32_t fg, uint32_t bg) {
    if (ch < 32 || ch > 127) ch = '?';
    for (int row = 0; row < 8; row++) {
        unsigned char bits = font8x8[(int)ch][row];
        for (int col = 0; col < 8; col++) {
            putpixel(x + col, y + row, (bits & 0x80) ? fg : bg);
            bits <<= 1;
        }
    }
}

static void drawtext(const char* s, int x, int y, uint32_t fg, uint32_t bg) {
    int cx = x;
    while (*s) {
        if (*s == '\n') { cx = x; y += 10; }
        else { drawchar(*s, cx, y, fg, bg); cx += 8; }
        s++;
    }
}

// Mouse cursor
static int mouse_x = 400, mouse_y = 300;
static const uint8_t cursor[16][12] = {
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

static void drawCursor() {
    for (int r = 0; r < 16; r++)
        for (int c = 0; c < 12; c++) {
            if (cursor[r][c] == 1) putpixel(mouse_x + c, mouse_y + r, 0x000000);
            else if (cursor[r][c] == 2) putpixel(mouse_x + c, mouse_y + r, 0xFFFFFF);
        }
}

// Window
typedef struct {
    int x, y, w, h;
    char title[64];
    int active;
} Window;

static Window win = {50, 30, 400, 300, "Program Manager", 1};

static void drawWindow(Window* w) {
    // Background
    fillrect(w->x + 4, w->y + 24, w->w - 8, w->h - 28, 0xFFFFFF);
    // Border (3D)
    // Outer highlight
    hline(w->x, w->x + w - 1, w->y, 0xFFFFFF);
    vline(w->x, w->y, w->y + w->h - 1, 0xFFFFFF);
    // Outer shadow
    hline(w->x, w->x + w - 1, w->y + w->h - 1, 0x808080);
    vline(w->x + w->h - 1, w->y, w->y + w->h - 1, 0x808080);
    // Title bar
    fillrect(w->x + 4, w->y + 4, w->w - 8, 20, w->active ? 0x000080 : 0x808080);
    drawtext(w->title, w->x + 8, w->y + 8, 0xFFFFFF, w->active ? 0x000080 : 0x808080);
    // Buttons
    int by = w->y + 6;
    // Close
    fillrect(w->x + w - 24, by, 16, 16, 0xC0C0C0);
    drawtext("x", w->x + w - 20, by + 4, 0x000000, 0xC0C0C0);
    // Maximize
    fillrect(w->x + w - 42, by, 16, 16, 0xC0C0C0);
    drawtext("^", w->x + w - 38, by + 4, 0x000000, 0xC0C0C0);
    // Minimize
    fillrect(w->x + w - 60, by, 16, 16, 0xC0C0C0);
    drawtext("_", w->x + w - 56, by + 4, 0x000000, 0xC0C0C0);
    // Content
    drawtext("Welcome to ServerOS!", w->x + 14, w->y + 34, 0x000000, 0xFFFFFF);
    drawtext("Windows 3.1 style desktop.", w->x + 14, w->y + 49, 0x000000, 0xFFFFFF);
    drawtext("Move mouse to interact.", w->x + 14, w->y + 64, 0x000000, 0xFFFFFF);
}

// Mouse reading from /dev/input/mice
static int mouse_fd = -1;
static void initMouse() {
    mouse_fd = open("/dev/input/mice", O_RDONLY | O_NONBLOCK);
    if (mouse_fd < 0) {
        // Try /dev/input/mouse0
        mouse_fd = open("/dev/input/mouse0", O_RDONLY | O_NONBLOCK);
    }
}

static void updateMouse() {
    if (mouse_fd < 0) return;
    unsigned char buf[3];
    int n = read(mouse_fd, buf, 3);
    if (n == 3) {
        int dx = (signed char)buf[1];
        int dy = -(signed char)buf[2];
        mouse_x += dx;
        mouse_y += dy;
        if (mouse_x < 0) mouse_x = 0;
        if (mouse_y < 0) mouse_y = 0;
        if (mouse_x >= screen_w) mouse_x = screen_w - 1;
        if (mouse_y >= screen_h) mouse_y = screen_h - 1;
    }
}

int main() {
    // Open framebuffer
    fb_fd = open("/dev/fb0", O_RDWR);
    if (fb_fd < 0) {
        perror("open /dev/fb0");
        return 1;
    }
    
    if (ioctl(fb_fd, FBIOGET_VSCREENINFO, &vinfo) < 0) {
        perror("ioctl vinfo");
        return 1;
    }
    if (ioctl(fb_fd, FBIOGET_FSCREENINFO, &finfo) < 0) {
        perror("ioctl finfo");
        return 1;
    }
    
    screen_w = vinfo.xres;
    screen_h = vinfo.yres;
    screen_bpp = vinfo.bits_per_pixel;
    screen_stride = finfo.line_length;
    
    fb_ptr = mmap(NULL, finfo.smem_len, PROT_READ | PROT_WRITE, MAP_SHARED, fb_fd, 0);
    if (fb_ptr == MAP_FAILED) {
        perror("mmap");
        return 1;
    }
    
    initMouse();
    
    // Main loop
    while (1) {
        // Clear screen with teal desktop
        fillrect(0, 0, screen_w, screen_h, 0x008080);
        
        // Draw window
        drawWindow(&win);
        
        // Draw cursor
        drawCursor();
        
        // Update mouse
        updateMouse();
        
        usleep(16000); // ~60fps
    }
    
    return 0;
}
