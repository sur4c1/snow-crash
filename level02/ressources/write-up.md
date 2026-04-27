Level 02 starts with a `level02.pcap` file. Wireshark seems the right tool to analyze it.

```bash
tshark -r level02.pcap -T fields -e data | xxd -r -p | grep -ia Password | cat -e
> Password: ft_wandr^?^?^?NDRel^?L0L^M^@^M$
```

Knowing that `^?` is a backspace, we can reconstruct the password by removing the backspace and the character before it, which gives us `ft_waNDReL0L`.
