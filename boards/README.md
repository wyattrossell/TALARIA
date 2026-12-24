# Boards

One folder per board. Each holds that board's kernel settings, patches, device tree, firmware list and hardware description file. Nothing outside this folder may depend on a particular board.

| Folder | Board | Filled in |
|---|---|---|
| `q6a/` | Radxa Dragon Q6A, the TALARIA-8 MK1. Its device tree is written from `docs/hardware/HARDWARE_MAP.md`. | Milestone 5 |
| `generic-arm64/` | The virtual machine image that CI builds and boots | Milestone 3 |
