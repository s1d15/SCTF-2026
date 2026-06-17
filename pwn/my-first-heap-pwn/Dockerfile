FROM pwn.red/jail
COPY --from=ubuntu:18.04 / /srv
COPY ./chal /srv/app/run
COPY ./libc.so.6 /srv/app/libc.so.6
COPY ./ld-linux-x86-64.so.2 /srv/app/ld-linux-x86-64.so.2
COPY ./flag.txt /srv/app/flag.txt
RUN chmod +x /srv/app/run
