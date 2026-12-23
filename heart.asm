# Heart outline on a 16x16 display
# address 0 = bottom left, 255 = top right
#
# r0 = pixel address
# r1 = number of pixels
# r2 = return address
# r3 = step to the next pixel (255 = -1, 241 = -15, 240 = -16, 239 = -17)

    lcdclr

# lower right edge
    ldi r0, 40
    ldi r1, 6
    ldi r3, 17
    ldi r2, a
    jmpi line
a:
# right side
    ldi r0, 142
    ldi r1, 4
    ldi r3, 16
    ldi r2, b
    jmpi line
b:
# right bump
    ldi r0, 205
    ldi r1, 2
    ldi r3, 15
    ldi r2, c
    jmpi line
c:
    ldi r0, 219
    ldi r1, 2
    ldi r3, 255
    ldi r2, d
    jmpi line
d:
    ldi r0, 201
    ldi r1, 2
    ldi r3, 239
    ldi r2, e
    jmpi line
e:
# left bump
    ldi r0, 183
    ldi r1, 2
    ldi r3, 15
    ldi r2, f
    jmpi line
f:
    ldi r0, 213
    ldi r1, 3
    ldi r3, 255
    ldi r2, g
    jmpi line
g:
    ldi r0, 194
    ldi r1, 2
    ldi r3, 239
    ldi r2, h
    jmpi line
h:
# left side
    ldi r0, 161
    ldi r1, 3
    ldi r3, 240
    ldi r2, i
    jmpi line
i:
# lower left edge
    ldi r0, 114
    ldi r1, 6
    ldi r3, 241
    ldi r2, done
    jmpi line

done:
    halt

# draw r1 pixels, starting at r0, moving by r3
line:
    lcdin r0, 48
    lcdrf
    add r0, r3
    dec r1
    jnzi line
    jmp r2