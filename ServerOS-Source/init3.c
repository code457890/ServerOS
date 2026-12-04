#include <unistd.h>
#include <sys/mount.h>
#include <sys/wait.h>
#include <stdlib.h>
#include <stdio.h>
#include <fcntl.h>
#include <sys/stat.h>

static inline unsigned char inb(unsigned short port) {
    unsigned char ret;
    __asm__ volatile ("inb %1, %0" : "=a"(ret) : "Nd"(port));
    return ret;
}

static inline void outb(unsigned short port, unsigned char val) {
    __asm__ volatile ("outb %0, %1" : : "a"(val), "Nd"(port));
}

static void serial_putc(char c) {
    while (!(inb(0x3F8 + 5) & 0x20)) {}
    outb(0x3F8, c);
}

static void serial_print(const char* s) {
    while (*s) serial_putc(*s++);
}

int main() {
    // Init serial
    outb(0x3F8 + 1, 0x00);
    outb(0x3F8 + 3, 0x80);
    outb(0x3F8 + 0, 0x03);
    outb(0x3F8 + 1, 0x00);
    outb(0x3F8 + 3, 0x03);
    outb(0x3F8 + 2, 0xC7);
    outb(0x3F8 + 4, 0x0B);
    
    serial_print("init: starting\\n");
    
    // Create directories
    mkdir("/proc", 0755);
    mkdir("/sys", 0755);
    mkdir("/dev", 0755);
    mkdir("/tmp", 0755);
    mkdir("/run", 0755);
    
    // Mount essential filesystems
    if (mount("proc", "/proc", "proc", 0, NULL) < 0) {
        serial_print("init: failed to mount proc\\n");
    } else {
        serial_print("init: proc mounted\\n");
    }
    
    if (mount("sysfs", "/sys", "sysfs", 0, NULL) < 0) {
        serial_print("init: failed to mount sysfs\\n");
    } else {
        serial_print("init: sysfs mounted\\n");
    }
    
    if (mount("devtmpfs", "/dev", "devtmpfs", 0, NULL) < 0) {
        serial_print("init: failed to mount devtmpfs\\n");
        mount("tmpfs", "/dev", "tmpfs", 0, "mode=0755");
    } else {
        serial_print("init: devtmpfs mounted\\n");
    }
    
    // Check if bash exists
    if (access("/usr/bin/bash", X_OK) == 0) {
        serial_print("init: /usr/bin/bash exists\\n");
    } else {
        serial_print("init: /usr/bin/bash NOT found!\\n");
    }
    
    // Check if dynamic linker exists
    if (access("/lib64/ld-linux-x86-64.so.2", F_OK) == 0) {
        serial_print("init: ld-linux exists\\n");
    } else {
        serial_print("init: ld-linux NOT found!\\n");
    }
    
    // Start X11 in background
    if (fork() == 0) {
        serial_print("init: child starting X11...\\n");
        execl("/usr/bin/startx", "startx", "--", ":0", "vt7", NULL);
        serial_print("init: startx failed\\n");
        _exit(0); // Don't fail init if X11 fails
    }
    
    // Start bash
    serial_print("init: starting bash...\\n");
    execl("/usr/bin/bash", "bash", "-l", NULL);
    
    // If bash fails, try sh
    serial_print("init: bash failed, trying sh...\\n");
    execl("/bin/sh", "sh", NULL);
    
    // If everything fails
    serial_print("init: all exec failed\\n");
    // Don't exit - just hang
    while (1) { __asm__ volatile ("hlt"); }
    return 1;
}
