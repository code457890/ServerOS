#include "vbe.h"

VideoMode video = {0, 0, 0, 0, nullptr};

static const u32 MULTIBOOT_INFO_VIDEO = 1 << 2;

void vbe_init(u32 mboot_info_ptr) {
    volatile u32* info = (volatile u32*)mboot_info_ptr;
    u32 flags = info[0];  // offset 0

    if (!(flags & MULTIBOOT_INFO_VIDEO)) {
        // No framebuffer info from GRUB; try standard VGA text? For now, give up graphics.
        video.width = 0;
        video.height = 0;
        return;
    }

    // Offsets into multiboot info structure (32-bit fields):
    // 0 flags, 4 mem_lower, 8 mem_upper, 12 boot_device, 16 cmdline,
    // 20 mods_count, 24 mods_addr, 28-40 syms (4 u32s), 40 mmap_length,
    // 44 mmap_addr, 48 drives_length, 52 drives_addr, 56 config_table,
    // 60 boot_loader_name, 64 apm_table, 68 vbe_control_info,
    // 72 vbe_mode_info, 76 vbe_mode (u16), 78 vbe_interface_seg (u16),
    // 80 vbe_interface_off (u16), 82 vbe_interface_len (u16)
    // Then framebuffer section starts at byte 84 (u32 index 21).

    volatile u32* fb = &info[21];  // byte offset 84

    // framebuffer_addr is u64 at byte 84-91
    u32 fb_addr_lo = fb[0];                       // byte 84
    u32 fb_addr_hi = fb[1];                       // byte 88 (should be 0)
    u32 pitch      = fb[2];                       // byte 92
    u32 width      = fb[3];                       // byte 96
    u32 height     = fb[4];                       // byte 100
    u8  bpp        = (u8)(fb[5] & 0xFF);          // byte 104
    u8  ftype      = (u8)((fb[5] >> 8) & 0xFF);   // byte 105

    video.width  = (u16)width;
    video.height = (u16)height;
    video.pitch  = pitch;
    video.bpp    = bpp;
    video.fb     = (u8*)(u32)fb_addr_lo;  // map framebuffer

    (void)ftype;
}
