This time we only get a binary `level13` that has the setuid bit set.

Upon exection, we are faced the following:

```bash
level13@SnowCrash:~$ ./level13
UID 2013 started us but we we expect 4242
```

After some tinkering with `gdb`, the process is checking for the UID, and compares it to `0x1092` ($4242$).
We can add a breakpoint at the conditional jump to force the branch we want, on the `UID == 4242` branch, the programs gives us the flag directly.

```bash
level13@SnowCrash:~$ gdb -ex "b *0x804859f" -ex "run" -ex 'set $eflags |= 0x40' -ex 'continue' --batch level13
Breakpoint 1 at 0x804859f

Breakpoint 1, 0x0804859f in main ()
your token is 2A31L79asukciNyi8uppkEuSx
[Inferior 1 (process 2800) exited with code 050]
```

Boom.
