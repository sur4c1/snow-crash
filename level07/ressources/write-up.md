This time, we are given a binary executable with the setuid and setgid bits set. Executing it gives us the `flag07` privilegies.

It does not `strings` to anything usefull and execute doing nothing visible at first glance apart from printing `level07`.

Lets try to debug it via `gdb`.

We can see that it gets its EUID and EGID and sets them as RESUID and RESGID, as before.

Then it reads the env for the variable LOGNAME.

And executes the results of `asprintf("/bin/echo %s", $LOGNAME)` with the `system` function. We can set `LOGNAME='$(getflags)'`, it gives will execute the subshell and gives us the flag.
