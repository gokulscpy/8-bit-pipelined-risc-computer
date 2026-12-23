import re
import sys
from enum import Enum, auto
from dataclasses import dataclass, field
from typing import Optional

print('Assembler started')
#Kind of operands
class OperandKind(Enum):
    Imm = auto()
    Reg = auto()


#Operands
@dataclass
class Operand:
    kind: OperandKind
    value: any

    def __repr__(self) -> str:
        return f"{self.kind.name}:{self.value}"

#Specify the Type of Opcode as operandkind, shift, length
class OpcodeType(Enum):

    #No operands
    T0 = ()

    #Two Registers
    T1 = (
        (OperandKind.Reg, 12, 3),
        (OperandKind.Reg, 8, 3),
    )

    #1Register and 1 imm
    T2 = (
        (OperandKind.Reg, 2, 3),
        (OperandKind.Imm, 8, 8),
    )

    # Jump with register( 1reg,0imm)
    T3 = (
        (OperandKind.Reg, 8, 3),
    )

    #Jump Immediate(no reg)
    T4 = (
        (OperandKind.Imm, 8, 8),
    )

    T5=  (
        (OperandKind.Reg, 12, 3),
    )

    def __init__(self, *fields):
        self.fields = fields


#Opcodes
class Opcode(Enum):
    NOP =  (0x00, OpcodeType.T0)
    HALT = (0xFF, OpcodeType.T0)


    LCDCLR = (0x02,OpcodeType.T0)
    LCDRF =  (0x03,OpcodeType.T0)
    LCDIN =  (0xC8,OpcodeType.T2)

    MV =   (0x01, OpcodeType.T1)

    ADD =  (0x21, OpcodeType.T1)
    ADDC = (0x22, OpcodeType.T1)
    SUB =  (0x23, OpcodeType.T1)
    SUBC = (0x24, OpcodeType.T1)
    SHR =  (0x25, OpcodeType.T1)
    SHL =  (0x26, OpcodeType.T1)
    AND =  (0x27, OpcodeType.T1)
    XOR =  (0x28, OpcodeType.T1)
    OR =   (0x29, OpcodeType.T1)
    NOT = (0x2A, OpcodeType.T1)
    CMP =  (0x2B, OpcodeType.T1)
    TST =  (0x2C, OpcodeType.T1)

    INC = (0x2D, OpcodeType.T5)
    DEC = (0x2E, OpcodeType.T5)

    LDI =  (0x81, OpcodeType.T2)

    LDR =  (0x61, OpcodeType.T2)
    STR =  (0x62, OpcodeType.T2)

    ADDI = (0xA0, OpcodeType.T2)
    SUBI = (0xA1, OpcodeType.T2)
    TSTI = (0xA2, OpcodeType.T2)
    CMPI = (0xA3, OpcodeType.T2)

    ANDI = (0xE0, OpcodeType.T2)
    ORI =  (0xE1, OpcodeType.T2)
    XORI = (0xE2, OpcodeType.T2)


    JMP = (0x41, OpcodeType.T3)
    JZ =  (0x42, OpcodeType.T3)
    JC =  (0x43, OpcodeType.T3)
    JO =  (0x44, OpcodeType.T3)
    JNZ = (0x45, OpcodeType.T3)
    JNC = (0x46, OpcodeType.T3)
    JNO = (0x47, OpcodeType.T3)

    JMPI =(0xC1, OpcodeType.T4)
    JZI = (0xC2, OpcodeType.T4)
    JCI = (0xC3, OpcodeType.T4)
    JOI = (0xC4, OpcodeType.T4)
    JNZI =(0xC5, OpcodeType.T4)
    JNCI =(0xC6, OpcodeType.T4)
    JNOI =(0xC7, OpcodeType.T4)
    # directive
    D_ORG = (0x00, OpcodeType.T4)

    def __init__(self, base, opcode_type):
        self.base = base
        self.opcode_type = opcode_type




@dataclass
class Instruction:
    opcode: Opcode
    operands: list[Operand] = field(default_factory=list)
    address: Optional[int] = None
    encoding: Optional[int] = None
    labels: list[str] = field(default_factory=list)

    def __repr__(self):
        s= self.opcode.name
        for op in self.operands:
            s += " " + repr(op)
        return s


@dataclass
class AssemblyParser:

    program: list[Instruction] = field(default_factory=list)
    #Error message and Abort
    def error(self,message):
        consumed = len(self.current_contents)-len(self.current_input)
        consumed_lines = self.current_contents[0:consumed].split("\n")
        line_num = len(consumed_lines)
        col_num = len(consumed_lines[-1])
        remaining_line = self.current_input.split("\n")[0]
        sys.stderr.write(f"{self.current_file}:{line_num}:{col_num}\n")
        sys.stderr.write(f"    {consumed_lines[-1]}{remaining_line}\n")
        sys.stderr.write(" " * (4 + col_num) + "^\n")
        sys.stderr.write(message + "\n")
        sys.exit(1)

    def parse_file(self, file: str):
        self.current_file = file
        with open(file, "r") as i:
            self.current_input = i.read()
            self.current_contents = self.current_input
        self.parse_program()
        self.current_file = None
        self.current_contents = None
        self.current_input = None

    #Parse an entire program
    def parse_program(self):
        self.skip()
        labels = []
        while len(self.current_input) > 0:
            if m := self.consume_regex(r'([A-Za-z_]\w*)\s*:'):
                labels.append(m[1])
                continue
            inst = self.parse_instruction()
            inst.labels = labels
            labels = []
            self.program.append(inst)
        if labels:
            self.error("Label has no instruction after it")

    # Parse an Instruction
    def parse_instruction(self):
        for opcode in Opcode:
            if self.consume_identifier(opcode.name):
                break
        else:
            self.error("Unknown opcode")

        return self.parse_instruction_operands(opcode)

    def parse_instruction_operands(self, opcode):
        fields = opcode.opcode_type.fields
        operands = []

        for i, (kind, shift, width) in enumerate(fields):
            if kind == OperandKind.Reg:
                operands.append(self.parse_register())
            else:
                operands.append(self.parse_immediate())

            if i < len(fields) - 1:
                if not self.consume_regex(r","):
                    self.error("Expected ',' between operands")



        return Instruction(opcode, operands)

        # Parse a register
    def parse_register(self) -> Operand:
        idx = int(self.parse_regex(r'r([0-4])\b', "expected a register")[1])+1
        return Operand(OperandKind.Reg, idx)

        # Parse Immediate code
    def parse_immediate(self) -> Operand:
        if m := self.consume_regex(r'[A-Za-z_]\w*'):  # new
            return Operand(OperandKind.Imm, m[0])  # new
        base = 10
        digits = r'[0-9_]+\b'
        if m := self.consume_regex(r'0[xb]', skip=False):
            prefix = m[0].lower()
            if prefix == "0x":
                base = 16
                digits = r'[0-9a-fA-F_]+\b'
            elif prefix == "0b":
                base = 2
                digits = r'[01_]+\b'
        value = self.parse_regex(digits, f"expected a base-{base} integer")
        value = int(value[0].replace("_", ""), base)
        return Operand(OperandKind.Imm, value)



    # Skip over white space and comments
    def skip(self):
        while True:
            #Skip over whitespace
            if self.consume_regex(r'\s+', skip=False):
                continue
            #Skip single line comments # and //
            if self.consume_regex(r'(#|//).*[\n$]', skip=False):
                continue
            #Skip multiline comments of'/*....*/'
            if self.consume_regex(r'(?s)/\*.*\*/', skip=False):
                continue
            break

    def consume_identifier(self, identifier:str) -> bool:
        if self.consume_regex(rf'{identifier}\b'):
            return True
        return False
    #Consume a regular expression gobble white space
    def consume_regex(self, regex, skip: bool = True) -> Optional[re.Match]:
        if m := re.match(regex, self.current_input, re.IGNORECASE):
            self.current_input=self.current_input[len(m[0]):]
        if skip:
            self.skip()
        return m


    #Parse a regex print error other wise
    def parse_regex(self, regex, error_message: Optional[str] = None) -> re.Match:
        if m := self.consume_regex(regex):
            return m
        self.error(error_message or f"expected '{regex}")
@dataclass
class Layouter:
    current_address: int = 0

    def layout_program(self, program: list[Instruction]):
        labels = {}

        #assign addresses and record labels
        for inst in program:
            self.layout_instruction(inst)
            for name in inst.labels:
                if name in labels:
                    raise ValueError(f"Duplicate label: {name}")
                labels[name] = inst.address

        #replace label names with addresses
        for inst in program:
            for op in inst.operands:
                if op.kind == OperandKind.Imm and isinstance(op.value, str):
                    if op.value not in labels:
                        raise ValueError(f"Undefined label: {op.value}")
                    op.value = labels[op.value]

    def layout_instruction(self, inst: Instruction):
        if inst.opcode == Opcode.D_ORG:
            org_address= inst.operands[0].value
            if self.current_address > org_address:
                raise ValueError(f'ERROR: current address : {self.current_address} is bigger than .org address : {org_address}')
            self.current_address=org_address
            inst.address = org_address
            return

        inst.address = self.current_address
        self.current_address += 1

class InstructionEncoder:
    def encode_program(self, program):
        for instruction in program:
            self.encode_instruction(instruction)

        return program

    def encode_instruction(self, instruction):

        # Ignore .org directive
        if instruction.opcode == Opcode.D_ORG:
            instruction.encoding = None
            return instruction

        # Get opcode base value
        encoding = instruction.opcode.base

        # Get operand field specifications
        fields = instruction.opcode.opcode_type.fields

        # Check operand count
        if len(instruction.operands) != len(fields):
            raise ValueError(
                f"{instruction.opcode.name}: Expected "
                f"{len(fields)} operands, got "
                f"{len(instruction.operands)}"
            )

        # Encode each operand
        for operand, (kind, shift, width) in zip(
                instruction.operands, fields
        ):

            # Check operand type
            if operand.kind != kind:
                raise ValueError(
                    f"{instruction.opcode.name}: Expected "
                    f"{kind.name}, got {operand.kind.name}"
                )

            value = operand.value

            # Check value range
            if not isinstance(value, int):
                raise ValueError("Operand must be an integer")

            if value < 0 or value >= (1 << width):
                raise ValueError(
                    f"Operand value {value} does not fit "
                    f"in {width} bits"
                )

            # Shift operand into its correct position
            encoded_operand = value << shift

            # Combine operand with opcode
            encoding |= encoded_operand

            # Ensure instruction fits in 16 bits
        if encoding > 0xFFFF:
            raise ValueError(
                f"Instruction encoding exceeds 16 bits: {encoding:X}"
                )

        instruction.encoding = encoding

        return instruction



def write_output(program, filename="output.txt", memory_size=255):

    # Initialize memory with zeroes
    memory = [0x0000] * memory_size

    # Sort instructions by address
    sorted_program = sorted(program, key=lambda inst: inst.address)

    for instruction in sorted_program:

        # Ignore directives
        if instruction.opcode == Opcode.D_ORG:
            continue

        address = instruction.address

        if not 0 <= address < memory_size:
            raise ValueError(f"Address {address} is outside memory")

        if instruction.encoding is None:
            raise ValueError(
                f"Instruction at address {address} is not encoded"
            )

        memory[address] = instruction.encoding

    # Write hexadecimal values to file
    with open(filename, "w") as f:
        for value in memory:
            f.write(f"{value:04X}\n")

    print(f"Machine code written to {filename}")


if __name__ == "__main__":

    parser = AssemblyParser()
    parser.parse_file("input.asm")

    program = parser.program
    print('program parsed')
    # Layout
    layouter = Layouter()
    layouter.layout_program(program)

    # Encode
    encoder = InstructionEncoder()
    encoder.encode_program(program)

    # Print assembly listing
    print("\nAssembly listing:")

    for instruction in program:
        if instruction.opcode == Opcode.D_ORG:
            print(f"{instruction.address:04X}: {instruction}")
        else:
            print(
                f"{instruction.address:04X}: "
                f"{instruction} -> {instruction.encoding:04X}"
            )

    # Generate machine code file
    write_output(program, "output.txt", 255)
