# Multiboot header + entry point
.set MAGIC, 0x1BADB002
.set FLAGS, 0x00000007  # page align + memory info + video mode
.set CHECKSUM, -(MAGIC + FLAGS)

.section .multiboot, "a"
.align 4
.long MAGIC
.long FLAGS
.long CHECKSUM
# A.out kludge fields (not used)
.long 0, 0, 0, 0, 0
# Video mode request (linear graphics)
.long 0       # mode_type
.long 800     # width
.long 600     # height
.long 32      # depth

.section .data
.align 4
.global mboot_ptr
mboot_ptr:
.long 0

.section .bss
.align 16
stack_bottom:
.skip 16384
stack_top:

.section .text
.global _start
.type _start, @function
_start:
    # Save multiboot info pointer (in EBX per multiboot spec)
    movl %ebx, mboot_ptr
    # Set up stack
    movl $stack_top, %esp
    # Clear direction flag
    cld
    call kernel_main
    cli
1:
    hlt
    jmp 1b

.size _start, . - _start
