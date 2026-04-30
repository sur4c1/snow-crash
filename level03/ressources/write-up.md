The level starts with a binary in the home directory that, when executed, prints the following message: `Exploit me`.

Using `gdb`, we can reverse the binary and look up what it does, as it is very small.

It first puts the current EGID into the stack at offset 0x18 and the current EUID at offset 0x1c.
Then it calls `setresgid(EGID, EGID, EGID)` and `setresuid(EUID, EUID, EUID)`, which - since the binary belongs to the flag03 user and has the setuid bit set - gives us the privileges of that user to the current process.
Doing so the rest of the code is executed with the privileges of the flag03 user.

Finally it calls `system("/bin/env echo Exploit me")`. (that's the interesting part)

We are going to try to override the `echo` command with our own "echo" script (under /tmp) that will just call `/bin/getflag`, and call the binary with the `PATH` variable set to /tmp.

```bash
PATH=/tmp ./level03
```

And boom, we get the flag.
