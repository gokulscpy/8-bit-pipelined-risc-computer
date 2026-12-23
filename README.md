# 8-bit-pipelined-risc-computer

**Design and Implementation of a Custom 8-bit Pipelined RISC-Inspired Processor Based on Harvard Architecture, Along with a Python-Based Assembler, Using Digital Logic Sim by Sebastian Lague.**

## Overview

A custom 8-bit pipelined RISC-inspired computer designed and implemented from the ground up using Digital Logic Sim.

The processor features a 16-bit instruction encoding, a two-stage instruction pipeline, a Harvard memory architecture, a custom instruction set, and a corresponding Python-based assembler.

## Architecture and Working

The computer uses an 8-bit program counter, five general-purpose registers, an 8-bit ALU, and 8-bit data RAM.

The assembled program is stored in a 256 × 16 ROM (256 instructions, each 16 bits wide). The ROM feeds a 16-bit instruction register, which holds the current instruction and allows the control logic to decode it into the appropriate control signals.

The processor implements a two-stage instruction pipeline, allowing instruction fetching and execution to overlap. During sequential execution, it targets a throughput of one instruction per clock cycle.

### Key Features

- 8-bit datapath and program counter.
- Five general-purpose registers.
- 8-bit Arithmetic Logic Unit (ALU).
- 16-bit instruction encoding.
- Two-stage instruction pipeline.
- Harvard architecture with separate program ROM and data RAM.
- Arithmetic, logical, shift, jump, and memory instructions.
- Carry-aware arithmetic supporting multi-byte operations.
- Conditional and immediate jump instructions.
- LCD output instructions.
- Custom Python-based assembler with label resolution and multi-file source support.

## Instruction Set Architecture (ISA)

The processor supports the following instructions.

### 1. Register-to-Register Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| MOV rd, rs | ssss dddd | `0x01` |
| ADD rd, rs | ssss dddd | `0x21` |
| ADDC rd, rs | ssss dddd | `0x22` |
| SUB rd, rs | ssss dddd | `0x23` |
| SUBC rd, rs | ssss dddd | `0x24` |
| SHR rd, rs | ssss dddd | `0x25` |
| SHL rd, rs | ssss dddd | `0x26` |
| AND rd, rs | ssss dddd | `0x27` |
| XOR rd, rs | ssss dddd | `0x28` |
| OR rd, rs | ssss dddd | `0x29` |
| NOT rd, rs | ssss dddd | `0x2A` |
| CMP rd, rs | ssss dddd | `0x2B` |
| TST rd, rs | ssss dddd | `0x2C` |
| INC rd, rs | ssss dddd | `0x2D` |
| DEC rd, rs | ssss dddd | `0x2E` |

### 2. Register-Based Jump Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| JMP rs | ssss 0000 | `0x41` |
| JZ rs | ssss 0000 | `0x42` |
| JC rs | ssss 0000 | `0x43` |
| JO rs | ssss 0000 | `0x44` |
| JNZ rs | ssss 0000 | `0x45` |
| JNC rs | ssss 0000 | `0x46` |
| JN0 rs | ssss 0000 | `0x47` |

### 3. Immediate Jump Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| JMPI # | 8-bit immediate | `0xC1` |
| JZI rs, # | 8-bit immediate | `0xC2` |
| JCI rs, # | 8-bit immediate | `0xC3` |
| JOI rs, # | 8-bit immediate | `0xC4` |
| JNZI rs, # | 8-bit immediate | `0xC5` |
| JNCI rs, # | 8-bit immediate | `0xC6` |
| JNOI rs, # | 8-bit immediate | `0xC7` |

### 4. Memory Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| LDR rd, a | 8-bit address | `0x61 + ((rd+1) << 2)` |
| STR rs, a | 8-bit address | `0x62 + ((rs+1) << 2)` |

### 5. Immediate Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| LDI rd, # | 8-bit immediate | `0x81 + ((rd+1) << 2)` |
| ADDI rd, # | 8-bit immediate | `0xA0 + ((rd+1) << 2)` |
| SUBI rd, # | 8-bit immediate | `0xA1 + ((rd+1) << 2)` |
| TSTI rd, # | 8-bit immediate | `0xA2 + ((rd+1) << 2)` |
| CMPI rd, # | 8-bit immediate | `0xA3 + ((rd+1) << 2)` |
| ANDI rd, # | 8-bit immediate | `0xE0 + ((rd+1) << 2)` |
| ORI rd, # | 8-bit immediate | `0xE1 + ((rd+1) << 2)` |
| XORI rd, # | 8-bit immediate | `0xE2 + ((rd+1) << 2)` |

### 6. System and LCD Instructions

| Instruction | Operand Encoding | Opcode |
|---|---|---|
| NOP | 0000 0000 | `0x00` |
| HALT | 0000 0000 | `0xFF` |
| LCDCLR | 0 | `0x02` |
| LCDRF | 0 | `0x03` |
| LCDIN rs, # | 8-bit immediate | `0xC8 + ((rs+1) << 2)` |

*Note: Opcode expressions represent register-dependent opcode calculations. Operand encoding describes the corresponding instruction fields.*

## Processor Design

![Custom 8-bit Pipelined RISC Processor](images/cpu.png)

## Demonstrations

### Video 1 – Processor Architecture and Working

[Watch Video 1](YOUR_FIRST_VIDEO_LINK)

### Video 2 – Instruction Execution and Programming

[Watch Video 2](YOUR_SECOND_VIDEO_LINK)

## Python Assembler

A custom Python-based assembler was developed for this processor.

The assembler converts assembly-language programs into machine code compatible with the processor's 16-bit instruction format.

### Features

- Custom instruction encoding.
- Label definition and resolution.
- Multi-file assembly source support.
- Machine-code generation.
- Support for the custom processor instruction set.

The assembler was developed by modifying, improving, and extending an existing implementation, with additional functionality tailored to this processor's architecture.

### Assembler Source Code

[View assembler.py](assembler/assembler.py)

## Example Assembly Programs

Two example assembly programs are included to demonstrate programming and instruction execution on the processor.

- [Example 1](assembler/Example_Codes/example1.asm)
- [Example 2](assembler/Example_Codes/example2.asm)

## Tools and Technologies

- **Digital Logic Sim** – Hardware design and simulation.
- **Python** – Custom assembler implementation.
- **Computer Architecture** – Processor design, instruction encoding, pipelining, and memory architecture.

## Acknowledgements

This project was made possible through inspiration, references, and tools shared by members of the open-source and educational communities.

- **Sebastian Lague:** For creating Digital Logic Sim, the digital logic simulator used to design and implement this processor. His work also helped inspire my exploration of computer architecture and digital logic.

- **FullXOR (YouTube):** For providing inspiration and motivation to build a custom 8-bit computer and explore processor design at a hardware level.

- **Fabian Schulski:** His Python assembler implementation served as a reference and inspiration for developing my assembler. I modified and extended it to support my custom processor architecture and instruction set, including instruction encoding, label resolution, multi-file source handling, and machine-code generation.

I am grateful to these creators for sharing their work and knowledge, which contributed to the development of this project.

### References

- [Digital Logic Sim – Sebastian Lague](https://github.com/SebLague/Digital-Logic-Sim)
- [FullXOR – YouTube Channel](https://www.youtube.com/@fulxorelectronics)
- [Fabian Schulski – Original Assembler Repository](https://github.com/fabianschuiki/superscalar-cpu)

---

**Developed as a personal exploration of computer architecture, digital logic design, and low-level programming.**
