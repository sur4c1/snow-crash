This level presents the same way as the previous one.

But this time we can read the token

```bash
level09@SnowCrash:~$ cat token
f4kmm6p|=�p�n��DB�Du{��
```

As expected the same exploit as before does not work.
Executing `./level09` asks us to provide only one arg.

Trying to pass a series of `aaaaaaaaaaaaaaa` as the argument, we see that is modifies each character by adding its index to it.

```bash
$ ./level09 aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
abcdefghijklmnopqrstuvwxyz{|}~
```

We can hypothise that token is the password or the flag encrypted using `level09`.

Using a small script `reverse.py` on it, we get the string `f3iji1ju5yuevaus41q1afiuq`, that is indeed the password of `flag09`.
Boom, we can connect and `getflag` there.
