import sys

with open("/home/user/level09/token", "rb") as f:
    i = 0
    while True:
        c = f.read(1)
        if not c or c == '\n':
            sys.stdout.write("\nEnd of file\n")
            break
        sys.stdout.write(chr(ord(c) - i))
        i += 1
