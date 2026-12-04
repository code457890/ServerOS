# ServerOS Linux

ServerOS is a real Ubuntu-based Linux server operating system designed for bare metal servers and virtual machines. It boots directly to a real Ubuntu terminal (not busybox) with full package management (`apt`), `sudo`, `curl`, `wget`, and custom server administration tools.

**Open Source** — Permission required for redistribution/reuploads. Credit required.

## 📦 Download

| Version | Architecture | File | Size |
|---------|-------------|------|------|
| v1.2 | x86_64 | [ServerOS v1.2.iso](https://github.com/code457890/ServerOS/releases/download/v1.2/ServerOS.v1.2.iso) | ~666MB |
| v1.2 | ARM64 | [ServerOS-ARM64-v1.2.iso](https://github.com/code457890/ServerOS/releases/download/v1.2/ServerOS-ARM64-v1.2.iso) | ~1.7GB |

## 🚀 Quick Start (VMware)

1. Download the ISO from the [Releases page](https://github.com/code457890/ServerOS/releases)
2. Create a new VM in VMware:
   - **Guest OS:** Other Linux 64-bit
   - **Firmware:** BIOS
   - **CD/DVD:** Connect ISO → Select `ServerOS v1.2.iso`
   - **Network Adapter:** NAT
   - **Hard Disk:** Add a virtual disk (SCSI)
3. Boot the VM
4. You'll see the splash screen, then the `Server#` prompt

## 🛠️ Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `edit <file>` | Edit a file with vim (color syntax highlighting, Ctrl+Q to save & quit) |
| `fex` | Interactive file explorer (arrow keys, Enter to open, `q` to quit) |
| `server-info` | Live system monitor (CPU, memory, network traffic, disk) |
| `sysinfo` | Detailed system information |
| `server-install [device]` | Install ServerOS to hard disk (auto-detects or specify `/dev/sda`) |
| `apt` | Package manager (`apt update`, `apt install python3`, etc.) |
| `sudo` | Run commands with elevated privileges |
| `curl`, `wget` | Download files |
| `ping`, `ip` | Network diagnostics |

## 📋 Features

- ✅ **Real Ubuntu terminal** — bash, apt, sudo, curl, wget, vim
- ✅ **Server# prompt** — shows current directory
- ✅ **Splash screen** — "ServerOS Linux v1.0" on boot
- ✅ **Writable filesystem** — overlay on tmpfs (apt installs persist during session)
- ✅ **Network ready** — DHCP client configured on boot
- ✅ **Custom commands** — edit, fex, server-info, sysinfo, server-install
- ✅ **Self-contained ISO** — no CD-ROM detection needed
- ✅ **No GUI, no cursor** — pure terminal server OS
- ✅ **Physical & VM support** — works on VMware and bare metal

## 💻 Installation to Hard Disk

```bash
Server# server-install
# Or specify device:
Server# server-install /dev/sda
```

The installer will:
1. Partition the disk (boot + root)
2. Format with ext4
3. Copy the rootfs
4. Install GRUB bootloader
5. Reboot from disk

## 🖥️ System Requirements

- **Architecture:** x86_64 (ARM64 version available separately)
- **RAM:** 512MB minimum, 1GB recommended
- **Disk:** 5GB minimum
- **Boot:** BIOS or UEFI-CSM

## 📄 License & Redistribution

ServerOS is **open source**, but the following terms apply:

- **Redistribution/Reuploads:** You must obtain explicit permission from the creator before redistributing, reuploading, or distributing modified or unmodified copies of ServerOS (including ISOs, rootfs, or any derivative files).
- **Attribution:** You must credit the creator (fredd) in any redistribution, derivative work, or public use of ServerOS.
- **Commercial Use:** Contact the creator for commercial licensing terms.

See [LICENSE](LICENSE) for full terms.

## 🗺️ Roadmap

- [x] v1.0 — Initial release with basic terminal
- [x] v1.1 — Custom commands + splash screen
- [x] v1.2 — Writable filesystem + network support
- [ ] v1.3 — Optional GUI (Openbox + Xorg)
- [ ] v2.0 — UEFI boot support

## 🤝 Attribution

Created by **fredd**. If you redistribute or create derivative works, you must credit fredd and obtain permission for reuploads.

---

**ServerOS Linux** — A real Linux server OS, built on Ubuntu.
