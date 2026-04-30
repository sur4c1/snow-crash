This time, we are given a binary executable with the setuid and setgid bits set. Executing it gives us the `flag07` privilegies.

It does not `strings` to anything usefull and execute doing nothing visible at first glance apart from printing `level07`.

Lets try to debug it via `gdb`.

It seems it reads the env for the variable LOGNAME.

And executes the results of `asprintf("/bin/echo %s", $LOGNAME)` with the `system` function. We can set `LOGNAME='$(getflags)'`, so it would execute the subshell and gives us the flag.

And indeed, boom
