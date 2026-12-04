#ifndef VBE_H
#define VBE_H

#include "types.h"

// Multiboot framebuffer info (type == 1)
struct MbootFBInfo {
    u32 addr;        // physical address of framebuffer
    u32 pitch;       // bytes per scanline
    u32 width;
    u32 height;
    u8  bpp;         // bits per pixel
    u8  type;        // 1 = indexed, 2 = direct RGB
    u8  red_pos, red_mask_size;
    u8  green_pos, green_mask_size;
    u8  blue_pos, blue_mask_size;
};

// Video mode info (what the rest of the OS uses)
struct VideoMode {
    u16 width;
    u16 height;
    u32 pitch;       // bytes per scanline
    u8  bpp;         // bits per pixel
    u8* fb;          // framebuffer pointer (mapped)
};

extern VideoMode video;

// Called early by kernel to discover VBE framebuffer from GRUB multiboot info
void vbe_init(u32 mboot_info_ptr);

#endif
