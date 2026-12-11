# OS/161 Operating System Development

**Course:** CPEN 331 – Operating Systems  
**Language:** C  
**Platform:** OS/161 (MIPS)

## Overview

Extended the OS/161 educational operating system by implementing kernel functionality for process management and virtual memory.

## Key Features

- **Process Management:** Implemented system calls including `fork()`, `execv()`, `waitpid()`, `getpid()`, and `_exit()`.
- **Virtual Memory:** Developed page tables, physical memory allocation, and address space management.
- **Swap Management:** Implemented disk-backed page swapping and clock-based page replacement.
- **TLB Management:** Implemented TLB synchronization and shootdowns across multiple CPUs.

## Technologies

C, OS/161, MIPS, GDB, Git

## Screenshots

| Screenshot | Description |
|---|---|
| ![Kernel Initialization](kernel-boot.png) | **Kernel Initialization:** Physical memory setup, coremap initialization, swap setup, and CPU detection. |
| ![Kernel Tests](kernel-tests.png) | **Kernel Testing:** Successful kernel allocation and synchronization tests. |
| ![Memory Tests](memory-stress-tests.png) | **Memory Testing:** Successful `forktest` and `matmult` execution under constrained physical memory. |

## Note

Source code is not publicly available due to university course restrictions. This repository serves as an overview of the project's functionality and technical contributions.
