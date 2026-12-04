# ServerOS — Custom OS in C++ (multiboot, GRUB ISO)
# Windows 3.1 style GUI with mouse cursor
#
#   make        -> build ServerOS.iso
#   make run    -> boot in QEMU
#   make clean

CC      = g++
AS      = nasm
LD      = ld

CFLAGS  = -m32 -ffreestanding -O2 -Wall -Wextra \
          -fno-exceptions -fno-rtti -fno-stack-protector \
          -fno-leading-underscore -nostdlib -I include

ASFLAGS = -f elf32

LDFLAGS = -m elf_i386 -T linker.ld -nostdlib

OBJS = build/boot.o \
       build/gdt.o \
       build/idt.o \
       build/kernel.o \
       build/vbe.o \
       build/gfx.o \
       build/font.o \
       build/mouse.o \
       build/window.o \
       build/vga.o \
       build/keyboard.o

.PHONY: all run clean

all: ServerOS.iso

build:
	mkdir -p build

build/boot.o: src/boot.s | build
	as --32 src/boot.s -o build/boot.o

build/gdt.o: src/gdt.asm | build
	$(AS) $(ASFLAGS) src/gdt.asm -o build/gdt.o

build/idt.o: src/idt.asm | build
	$(AS) $(ASFLAGS) src/idt.asm -o build/idt.o

build/%.o: src/%.cpp | build
	$(CC) $(CFLAGS) -c $< -o $@

build/font.o: src/font.c | build
	$(CC) -m32 -ffreestanding -O2 -Wall -Wextra -nostdlib -I include -c src/font.c -o $@

ServerOS.bin: $(OBJS) linker.ld
	$(LD) $(LDFLAGS) $(OBJS) -o ServerOS.bin

ServerOS.iso: ServerOS.bin
	rm -rf iso
	mkdir -p iso/boot/grub
	cp ServerOS.bin iso/boot/ServerOS.bin
	printf 'set timeout=0\nset default=0\nset gfxpayload=800x600x32\nmenuentry "ServerOS" {\n  multiboot /boot/ServerOS.bin\n  boot\n}\n' > iso/boot/grub/grub.cfg
	grub-mkrescue -o ServerOS.iso iso 2>/dev/null

run: ServerOS.iso
	qemu-system-i386 -cdrom ServerOS.iso -m 64M -vga std -rtc base=localtime

clean:
	rm -rf build iso ServerOS.bin ServerOS.iso
