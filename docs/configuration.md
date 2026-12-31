# Configuration

Override defaults in `~/.winbox/config` (shell-style `KEY=VALUE`):

```bash
# VM resources
VM_NAME=winbox
VM_RAM=4096          # MB
VM_CPUS=4
VM_DISK=30           # GB

# Network
HOST_IP=192.168.122.1

# Guest OS (server2022, server2025, win11, win10)
VM_OS=server2022

# Display backend (none, vnc, spice)
VM_DISPLAY=none

# Kernel debug
KDBG_PAGEWALK=false      # opt-in CR3 page-walk for VA reads (fixes E14 on Hyper-V enlightened hosts)

# Credentials
VM_USER=Administrator
VM_PASSWORD=WinboxP@ss123

# Paths
WINBOX_DIR=~/.winbox
VIRTIO_ISO_URL=https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/stable-virtio/virtio-win.iso
```

## Domain XML Hook

```bash
VM_XML_HOOK=python3 ~/bin/my-hook.py --flag
```

Used only by `winbox setup`. Instead of letting virt-install define the VM,
winbox runs `virt-install --print-xml --dry-run` and pipes each domain XML
through the hook: domain XML on stdin, domain XML on stdout. The hook runs
once per virt-install phase with `WINBOX_XML_PHASE=install|final` and
`WINBOX_VM_NAME` set; winbox then boots the install XML transiently and
defines the final one, as virt-install does. The hook must keep the domain
`<name>` unchanged; a non-zero exit or invalid XML aborts setup.

## Filesystem Layout

```
~/.winbox/
├── config                              # user config overrides (optional)
├── decomp/                             # private Docker/PyGhidra API state
│   ├── cache/binaries/                 # immutable full-SHA-256 PE copies
│   ├── projects/                       # durable version+SHA Ghidra projects
│   └── docker-build.log                # image-build diagnostics
├── jobs.json                           # background job state (cleared on winbox destroy)
├── .setup.lock                         # fcntl lock — serializes concurrent winbox setup
├── id_ed25519 / .pub                   # SSH keypair (generated during setup)
├── disk.qcow2                          # VM disk image
├── iso/
│   ├── SERVER_EVAL_x64FRE_en-us.iso    # Windows Server 2022 eval ISO
│   ├── SERVER2025_EVAL_x64FRE_en-us.iso # Windows Server 2025 eval ISO (--os server2025)
│   ├── WIN11_ENT_EVAL_x64FRE_en-us.iso # Windows 11 Enterprise eval ISO (--os win11)
│   ├── Win10_22H2_x64.iso              # Windows 10 22H2 consumer ISO (--os win10, pass --iso)
│   ├── virtio-win.iso                  # VirtIO drivers
│   ├── OpenSSH-Win64.zip               # bundled OpenSSH
│   ├── winfsp.msi                      # WinFsp installer
│   ├── virtiofs.exe                    # VirtIO-FS service binary
│   ├── python-3.13.13-amd64.exe        # Python 3.13 installer for the guest
│   ├── x64dbg.zip                      # x64dbg snapshot (extracted to C:\Tools\x64dbg)
│   ├── spice-guest-tools.exe           # QXL driver + vdagent (--display spice only)
│   └── unattend.img                    # built during setup
├── captures/                           # winbox capture — host-side pcaps
│   ├── capture-<ts>.pcap
│   └── capture.pid                     # pidfile for the running capture
├── sinkhole/                           # winbox sinkhole — DNS sinkhole state
│   ├── queries.log                     # captured C2 domains (tab-sep)
│   ├── sinkhole.pid
│   └── inetsim.conf                    # written by `sinkhole inetsim`
└── shared/                             # VirtIO-FS share <=> Z:\ in VM
    ├── tools/                          # your pentest tools
    ├── .msi/                           # staging dir for winbox msi (cleaned up per-run)
    └── loot/                           # output directory
        └── .jobs/                      # background job log files
```
