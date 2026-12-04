; ---------------------------------------------------------------------------
; boot.asm — 512-byte real-mode boot sector (floppy boot)
; Loads kernel.bin from sector 2 onwards into RAM at 0x100000,
; switches to protected mode, jumps to kernel entry.
; ---------------------------------------------------------------------------

[bits 16]
[org 0x7C00]

start:
    cli
    cld

    ; Set up stack
    mov ax, 0x0000
    mov ss, ax
    mov sp, 0x7C00
    mov ds, ax
    mov es, ax

    ; Print boot message
    mov si, msg_boot
    call print

    ; Load kernel from floppy: start at sector 2 (after boot sector)
    ; Load 60 sectors (30KB) — enough for our small kernel
    mov ax, 0x1000          ; segment = 0x1000 -> linear 0x10000
    mov es, ax
    xor bx, bx              ; offset 0 -> linear 0x10000
    ; Actually load at 0x100000 = segment 0x10000, offset 0.
    ; Real mode segment max is 0xFFFF, so we can't address 0x100000 directly
    ; with one segment. Use segment 0x1000, offset 0x0000 = 0x10000.
    ; Then after entering protected mode, we'll relocate/copy to 0x100000.
    ; Simpler: load at 0x10000 (64K) then move to 0x100000 in PM.

    mov ah, 0x02            ; read sectors
    mov al, 60              ; sectors to read
    mov ch, 0               ; cylinder 0
    mov cl, 2               ; sector 2
    mov dh, 0               ; head 0
    mov dl, 0               ; drive 0 (floppy)
    int 0x13
    jc disk_error

    ; Print loaded message
    mov si, msg_loaded
    call print

    ; Load GDT
    lgdt [gdt_descriptor]

    ; Enter protected mode
    mov eax, cr0
    or  eax, 1
    mov cr0, eax

    ; Far jump to 32-bit code
    jmp 0x08:protected_mode

disk_error:
    mov si, msg_diskerr
    call print
    hlt
    jmp $

; ---------- 16-bit helpers ----------
print:
    lodsb
    test al, al
    jz .done
    mov ah, 0x0E
    int 0x10
    jmp print
.done:
    ret

; ---------- 32-bit protected mode entry ----------
[bits 32]
protected_mode:
    mov ax, 0x10            ; data segment selector
    mov ds, ax
    mov es, ax
    mov fs, ax
    mov gs, ax
    mov ss, ax

    ; Kernel was loaded at linear 0x10000 (segment 0x1000, offset 0).
    ; Copy it to 0x100000 (1MB) where the linker expects it.
    ; Source: 0x10000 (real mode: es=0x1000, but in PM ds=0x10 which is 0x100??)
    ; Hmm — in PM, segment 0x10 = base 0x1000 (GDT data segment base=0, limit=4GB)
    ; So we need to copy from physical 0x10000 to 0x100000.
    ; Using flat addressing (base=0), physical 0x10000 = linear 0x10000.

    mov esi, 0x10000        ; source (where boot sector loaded kernel)
    mov edi, 0x100000       ; destination (kernel link address)
    mov ecx, 60 * 512 / 4   ; copy 60 sectors = 30720 bytes = 7680 dwords
    rep movsd

    ; Jump to kernel entry point at 0x100000
    jmp 0x100000

; ---------- GDT ----------
gdt_start:
    dd 0, 0                 ; null descriptor

gdt_code:                   ; code segment: base=0, limit=4GB, present, ring0, executable
    dw 0xFFFF
    dw 0
    db 0
    db 0x9A
    db 0xCF
    db 0

gdt_data:                   ; data segment: base=0, limit=4GB, present, ring0, writable
    dw 0xFFFF
    dw 0
    db 0
    db 0x92
    db 0xCF
    db 0

gdt_end:

gdt_descriptor:
    dw gdt_end - gdt_start - 1
    dd gdt_start

; ---------- Messages ----------
msg_boot:   db "ServerOS booting...", 0
msg_loaded: db " kernel loaded.", 13, 10, 0
msg_diskerr:db " Disk error!", 13, 10, 0

; Pad to 510 bytes, add boot signature
times 510 - ($ - $$) db 0
dw 0xAA55
