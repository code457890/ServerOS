#include "mouse.h"
#include "io.h"

namespace mouse {

int cursor_x = 400;
int cursor_y = 300;
bool left_btn = false;
bool right_btn = false;

static bool left_prev = false;

// PS/2 mouse packet
static int8_t mx = 0, my = 0;
static uint8_t btns = 0;
static int packet_byte = 0;
static uint8_t packet[3];

static void mouse_wait_write() {
    int timeout = 100000;
    while (timeout--) {
        if (!(inb(0x64) & 0x02)) return;
    }
}

static void mouse_wait_read() {
    int timeout = 100000;
    while (timeout--) {
        if (inb(0x64) & 0x01) return;
    }
}

static void mouse_write(uint8_t data) {
    mouse_wait_write();
    outb(0x64, 0xD4); // tell controller to send to mouse
    mouse_wait_write();
    outb(0x60, data);
}

static uint8_t mouse_read() {
    mouse_wait_read();
    return inb(0x60);
}

void init() {
    // Enable auxiliary device (mouse)
    mouse_wait_write();
    outb(0x64, 0xA8);

    // Enable interrupts for mouse (IRQ12)
    mouse_wait_write();
    outb(0x64, 0x20); // read command byte
    mouse_wait_read();
    uint8_t status = inb(0x60);
    status |= 0x02; // enable mouse interrupt
    status &= ~0x20; // enable mouse clock
    mouse_wait_write();
    outb(0x64, 0x60); // write command byte
    mouse_wait_write();
    outb(0x60, status);

    // Reset mouse
    mouse_write(0xFF);
    mouse_read(); // ACK
    mouse_read(); // self-test result (0xAA)
    mouse_read(); // device ID (0x00)

    // Set default settings
    mouse_write(0xF6);
    mouse_read(); // ACK

    // Enable data reporting
    mouse_write(0xF4);
    mouse_read(); // ACK

    cursor_x = 400;
    cursor_y = 300;
}

bool clicked() {
    bool result = left_btn && !left_prev;
    left_prev = left_btn;
    return result;
}

void update() {
    // Check if data available
    if (!(inb(0x64) & 0x01)) return;
    uint8_t status = inb(0x64);
    if (!(status & 0x20)) return; // not from mouse

    uint8_t data = inb(0x60);

    if (packet_byte == 0) {
        // First byte: must have bit 3 set
        if (!(data & 0x08)) return;
        packet[0] = data;
        packet_byte = 1;
    } else if (packet_byte == 1) {
        packet[1] = data;
        packet_byte = 2;
    } else {
        packet[2] = data;
        packet_byte = 0;

        // Parse packet
        btns = packet[0] & 0x07;
        int dx = (int8_t)packet[1];
        int dy = (int8_t)packet[2];

        // Handle overflow
        if (packet[0] & 0x40) dx = 0;
        if (packet[0] & 0x80) dy = 0;

        // Y is inverted
        cursor_x += dx;
        cursor_y -= dy;

        // Clamp to screen (need video dimensions)
        // We'll clamp in the desktop code

        left_btn = (btns & 0x01) != 0;
        right_btn = (btns & 0x02) != 0;
    }
}

} // namespace mouse
