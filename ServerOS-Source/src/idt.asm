; ---------------------------------------------------------------------------
; idt.asm — Interrupt Descriptor Table
; ---------------------------------------------------------------------------
[bits 32]
[global idt_load]
[global idt_set_gate]
[global isr_common_stub]
[global irq_common_stub]
[extern idt_ptr]
[extern isr_handlers]

; 256 IDT entries, 8 bytes each = 2048 bytes
section .bss
align 8
idt_entries:
    resb 256 * 8
idt_ptr_descriptor:
    resw 1
    resd 1

section .text

; Common stub for exceptions WITH error code
; pushes 0 as "fake" error code so we can use one handler
isr_common_stub:
    pusha
    mov ax, ds
    push eax
    mov ax, 0x10
    mov ds, ax
    mov es, ax
    ; (interrupt handler dispatch - not implemented)
    pop eax
    mov ds, ax
    popa
    add esp, 8             ; pop error code + int number
    iret

; This won't be used directly; see macro-generated handlers below.
; We generate 256 small handlers that push the int number then jump to common.
%macro ISR_NOERR 1
global isr%1
isr%1:
    cli
    push byte 0
    push byte %1
    jmp isr_common_stub
%endmacro

%macro ISR_ERR 1
global isr%1
isr%1:
    cli
    push byte %1
    jmp isr_common_stub
%endmacro

; Generate all 256 (no error code for simplicity; real ones push on x86)
ISR_NOERR 0
ISR_NOERR 1
ISR_NOERR 2
ISR_NOERR 3
ISR_NOERR 4
ISR_NOERR 5
ISR_NOERR 6
ISR_NOERR 7
ISR_ERR   8
ISR_NOERR 9
ISR_ERR   10
ISR_ERR   11
ISR_ERR   12
ISR_ERR   13
ISR_ERR   14
ISR_NOERR 15
ISR_NOERR 16
ISR_NOERR 17
ISR_NOERR 18
ISR_NOERR 19
ISR_NOERR 20
ISR_NOERR 21
ISR_NOERR 22
ISR_NOERR 23
ISR_NOERR 24
ISR_NOERR 25
ISR_NOERR 26
ISR_NOERR 27
ISR_NOERR 28
ISR_NOERR 29
ISR_NOERR 30
ISR_NOERR 31

; IRQs 32-47
%macro IRQ 2
global irq%1
irq%1:
    cli
    push byte 0
    push byte %1
    jmp irq_common_stub
%endmacro

IRQ 32, 0
IRQ 33, 1
IRQ 34, 2
IRQ 35, 3
IRQ 36, 4
IRQ 37, 5
IRQ 38, 6
IRQ 39, 7
IRQ 40, 8
IRQ 41, 9
IRQ 42, 10
IRQ 43, 11
IRQ 44, 12
IRQ 45, 13
IRQ 46, 14
IRQ 47, 15

; irq_common_stub: acknowledge PIC, call handler, iret
irq_common_stub:
    pusha
    mov ax, ds
    push eax
    mov ax, 0x10
    mov ds, ax
    mov es, ax

    mov al, 0x20
    out 0x20, al
    cmp byte [esp + 32 + 4 + 4 + 8], 40   ; if irq >= 40, slave PIC
    jb .master_done
    out 0xA0, al
.master_done:
    pop eax
    mov ds, ax
    popa
    add esp, 8
    iret

; idt_set_gate:
;   edi = &idt_entries[index*8]
;   esi = handler address
;   dx  = selector
;   cl  = type attributes
idt_set_gate:
    mov [edi], si            ; offset low
    shr esi, 16
    mov [edi + 6], si        ; offset high
    mov [edi + 2], dx        ; selector
    mov byte [edi + 4], 0x8E ; present, ring 0, 32-bit gate (type_attr)
    ret

; idt_load: lidt [idt_ptr]
idt_load:
    lidt [idt_ptr_descriptor]
    ret
