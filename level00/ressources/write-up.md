Starting by finding all files owned by `level00` on the system, we got no results.
Trying the same thing for the user `flag00`, we find files named `john` in `/usr/sbin/`.

```bash
level00@SnowCrash:~$ find / -user flag00 2> /dev/null
/usr/sbin/john
```

The file contains the following content:

```
cdiiddwpgswtgt
```

It could look like a password, but doesn't work. The double ii hints at a caesar cipher, and indeed, shifting all letters by 15 to the right gives us the password `nottoohardhere` that works.
