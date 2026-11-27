// Box.asm   (K = 14, roll no. 2501730214)
// Box: starts at row 14, 20 rows tall, 16*((14 mod 4)+1) = 48 px wide (3 words)
// Key pressed -> black box. Key released -> box disappears.
// First word of row 14 = SCREEN + 32*14 = 16384 + 448 = 16832

(LOOP)
    @color          // default colour = white (0)
    M=0
    @KBD
    D=M
    @DRAW
    D;JEQ           // no key -> keep white
    @color
    M=-1            // key pressed -> black (-1 = all 16 bits set)

(DRAW)
    @16832          // addr = address of row 14, column 0
    D=A
    @addr
    M=D
    @20             // rows = 20
    D=A
    @rows
    M=D

(ROWLOOP)
    @color
    D=M
    @addr
    A=M
    M=D             // word 0 (pixels 0-15)
    A=A+1
    M=D             // word 1 (pixels 16-31)
    A=A+1
    M=D             // word 2 (pixels 32-47)

    @32             // next row: addr += 32
    D=A
    @addr
    M=D+M

    @rows           // rows--, repeat while rows > 0
    M=M-1
    D=M
    @ROWLOOP
    D;JGT

    @LOOP
    0;JMP
