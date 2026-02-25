import math

program_str = input()

tokens = program_str.split()
program = [int(b, 16) for b in tokens]

registers = [0, 0, 0, 0]
pc = 0  # Pointeur d'instruction

while pc < len(program):
    opcode = program[pc]

    if opcode == 0xFF:  # HLT
        break

    elif opcode == 0x01:  # MOV RX V
        reg_x = program[pc + 1]
        val_v = program[pc + 2]
        registers[reg_x] = val_v
        pc += 3

    elif opcode == 0x02:  # ADD RX RY
        reg_x = program[pc + 1]
        reg_y = program[pc + 2]
        registers[reg_x] = (registers[reg_x] + registers[reg_y]) % 256
        pc += 3

    elif opcode == 0x03:  # SUB RX RY
        reg_x = program[pc + 1]
        reg_y = program[pc + 2]
        registers[reg_x] = (registers[reg_x] - registers[reg_y]) % 256
        pc += 3

    elif opcode == 0x04:  # MUL RX RY
        reg_x = program[pc + 1]
        reg_y = program[pc + 2]
        registers[reg_x] = (registers[reg_x] * registers[reg_y]) % 256
        pc += 3

    elif opcode == 0x05:  # INC RX
        reg_x = program[pc + 1]
        registers[reg_x] = (registers[reg_x] + 1) % 256
        pc += 2

    elif opcode == 0x06:  # DEC RX
        reg_x = program[pc + 1]
        registers[reg_x] = (registers[reg_x] - 1) % 256
        pc += 2
    
    else:
        pc += 1

for r in registers:
    print(r)

