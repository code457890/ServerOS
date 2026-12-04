; ---------------------------------------------------------------------------
; gdt.asm — Global Descriptor Table
; ---------------------------------------------------------------------------
[bits 32]
[global gdt_load]
[global gdt_flush]
[extern gdt_ptr]

section .data
align 8
gdt_null:
    dd 0
    dd 0

; Code segment: base=0, limit=0xFFFFF, 4KB granularity, present, ring0, executable, readable
gdt_code:
    dw 0xFFFF       ; limit low
    dw 0            ; base low
    db 0            ; base mid
    db 0x9A         ; access (present, ring0, code, executable, readable)
    db 0xCF         ; granularity (4KB, 32-bit)
    db 0            ; base high

; Data segment: base=0, limit=0xFFFFF, present, ring0, writable
gdt_data:
    dw 0xFFFF
    dw 0
    db 0
    db 0x92         ; access (present, ring0, data, writable)
    db 0xCF
    db 0

gdt_end:

; GDT descriptor (limit 16-bit, base 32-bit)
gdt_descriptor:
    dw gdt_end - gdt_null - 1
    dd gdt_null

section .text
gdt_load:
    lgdt [gdt_descriptor]
    ret

gdt_flush:
    ; Reload segment registers and far jump to reset CS
    mov ax, 0x10        ; data segment selector
    mov ds, ax
    mov es, ax
    mov fs, ax
    mov gs, ax
    mov ss, ax
    jmp 0x08:.reload_cs   ; code segment selector
.reload_cs:
    ret
