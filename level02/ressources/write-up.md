Level 02 starts with a `level02.pcap` file. Wireshark seems the right tool to analyze it.

We then try to find any interesting data in the packet capture. By filtering for HTTP traffic, we can see that there is a POST request to `/login` with some data in the body. The data contains a field called `password` with the value `ft_wandr^?^?^?NDRel^?L0L^M^@^M$`.

```bash
tshark -r level02.pcap -T fields -e data | xxd -r -p | grep -ia Password | cat -e
> Password: ft_wandr^?^?^?NDRel^?L0L^M^@^M$
```

Knowing that `^?` is a backspace, we can reconstruct the password by removing the backspace and the character before it, which gives us `ft_waNDReL0L`.
