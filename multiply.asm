start:
# 6 x 7 by repeated addition
    ldi r0, 0
    ldi r1, 7
    ldi r2, 6
multiply:
    add r0, r2
    dec r1
    jnzi multiply        # backward jump
    str r0, 0x10         # 42
    str r0, 0xFF
    halt