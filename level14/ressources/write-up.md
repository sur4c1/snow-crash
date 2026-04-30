This time we are given absolutely nothing.
For real, we were looking for anything, but there is no file, no binary, no source code, nothing.

The only potential spot for more informations is `getflag` itself.

Well, let's debug that hoe then

```bash
level14@SnowCrash:~$ gdb -ex "b *0x8048990" -ex 'run' -ex 'set $eflags &= ~0x80' -ex "b *0x8048b0a" -ex "continue" -ex 'set $eax = 0xbc6' -ex 'continue' --batch  /bin/getflag
Breakpoint 1 at 0x8048990

Breakpoint 1, 0x08048990 in main ()
Breakpoint 2 at 0x8048b0a

Breakpoint 2, 0x08048b0a in main ()
Check flag.Here is your token : 7QiHafiNa3HVozsaXkawuYrTstxbpABHD8CPnHJ
[Inferior 1 (process 2811) exited normally]
```

What we did here :

- It executes `getflag` via `gdb` and modify two things.
- Firstly, at address point `0x8048990`, the program checks that `ptrace` did not return $-1$. We set the `SF` flag to false, telling the jump that the return value is positive.
- Secondly, at address point `0x8048b0a`, the program enter a if-forest to check the UID stored in `EAX` and returns the flag of the appropriate user. We set `EAX = 0xbc6` ($3014$), following the patern of `flagXX` having the UID `30XX`
- The program spits out the flag, as expected.

Easy right ?

By reversing it, we also saw that `getflag` has many protections against reverse and exploits. However, the only effect of `gdb` that is checked is `ptrace`, so we only needed to bypass this one, the other ones won't have detect us.

Bim bam boom, flag in the pocket. Let's move on to the next project 😎
