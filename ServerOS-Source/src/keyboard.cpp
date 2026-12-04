#include "keyboard.h"
#include "io.h"

namespace keyboard {

static const char scancode_set1[128] = {
    0,  27, '1','2','3','4','5','6','7','8','9','0','-','=','\b',
    '\t','q','w','e','r','t','y','u','i','o','p','[',']','\n', 0,
    'a','s','d','f','g','h','j','k','l',';','\'','`', 0, '\\',
    'z','x','c','v','b','n','m',',','.','/', 0, '*', 0, ' ', 0
};

bool shift = false;
char line_buf[256];
int line_len = 0;
bool line_ready = false;

void init() {
    // Enable keyboard scanning (already enabled by BIOS typically)
    line_len = 0;
    line_ready = false;
}

bool poll(char* c) {
    u8 status = inb(0x64);
    if (!(status & 0x01)) return false;  // no data in output buffer
    u8 sc = inb(0x60);

    if (sc & 0x80) {
        // key release
        u8 code = sc & 0x7F;
        if (code == 0x2A || code == 0x36) shift = false;
        return false;
    }

    if (sc == 0x2A || sc == 0x36) { shift = true; return false; }

    char ch = scancode_set1[sc];
    if (shift && ch >= 'a' && ch <= 'z') ch -= 32;

    if (ch == '\b') {
        if (line_len > 0) {
            line_len--;
            line_buf[line_len] = '\0';
        }
    } else if (ch == '\n') {
        line_buf[line_len] = '\0';
        line_ready = true;
    } else if (ch != 0 && line_len < 255) {
        line_buf[line_len++] = ch;
    }

    *c = ch;
    return true;
}

char readChar() {
    char c = 0;
    while (!poll(&c)) {
        pause();
    }
    return c;
}

} // namespace keyboard
