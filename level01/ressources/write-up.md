Trying the same trick as level00 yeild no results.

Looking into `/etc/passwd` we can see that the user `flag01` has a password hash of `42hDRfypTqqnw`.
Using`john`, as hinted in the previous level, but in a VM, to rip the passwd file, we can extract the password of `flag01` to be `abcdefg`, that works.

On the VM:

```
scp -P 4242 level01@<IP_ADDRESS>:/etc/passwd .
john/run/john passwd
```
