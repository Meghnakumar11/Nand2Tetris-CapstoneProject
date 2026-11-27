# Nand to Tetris Capstone – Make the Computer Draw a Box

## Project Overview
This capstone project implements the Hack Computer components and an assembler as part of Nand to Tetris I.

## Part A – Computer
- CPU.hdl
- Memory.hdl
- Computer.hdl

These components were tested using the Hardware Simulator test scripts.

## Part B – Assembler
- `assembler.py` implements a two-pass assembler.
- Converts Hack assembly instructions into 16-bit machine code.
- Supports labels, predefined symbols, and variables.
- Includes duplicate-label warning functionality.

## Part C – Box Program
- `Box.asm` draws a rectangle on the Hack screen.
- Box starts at row 14.
- Height: 20 rows.
- Width: 48 pixels (3 words).
- The rectangle is displayed when the Space key is pressed.

## Assembler Verification
The assembler was tested using Add, Max, Rect, and Pong programs and compared against official machine-code outputs.

## Files
HDL source files, assembler source, assembly programs, and generated Hack machine-code files are included in this repository.

## Files
HDL source files, assembler source, assembly programs, and generated Hack machine-code files are included in this repository.
