#ifndef KERNEL_H
#define KERNEL_H

#include <stdint.h>

// Video mode info filled by VESA driver
struct VideoMode {
    uint16_t width;
    uint16_t height;
    uint32_t pitch;       // bytes per scanline
    uint8_t  bpp;         // bits per pixel
    uint32_t* framebuffer; // linear framebuffer address
};

extern VideoMode video;

// Global state
extern volatile uint32_t ticks;
extern uint8_t running;

void kernel_main(void);
void kprintf(const char* fmt, ...);

#endif
