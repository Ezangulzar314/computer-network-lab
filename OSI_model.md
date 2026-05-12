# OSI Model - 7 Layers

| Layer | Name | Protocol/Examples | PDU |
|-------|------|-------------------|-----|
| 7 | Application | HTTP, FTP, SMTP, DNS | Data |
| 6 | Presentation | SSL/TLS, JPEG, MPEG | Data |
| 5 | Session | NetBIOS, RPC | Data |
| 4 | Transport | TCP, UDP | Segment |
| 3 | Network | IP, ICMP, OSPF | Packet |
| 2 | Data Link | Ethernet, PPP, MAC | Frame |
| 1 | Physical | Cables, Hubs, NIC | Bits |

## Key Differences: TCP vs UDP

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented | Connectionless |
| Reliability | Reliable (ACK/NAK) | Unreliable |
| Speed | Slower | Faster |
| Use cases | HTTP, FTP, Email | DNS, Video, Games |

## Subnetting Quick Reference

| CIDR | Subnet Mask | Hosts |
|------|-------------|-------|
| /24 | 255.255.255.0 | 254 |
| /25 | 255.255.255.128 | 126 |
| /26 | 255.255.255.192 | 62 |
| /30 | 255.255.255.252 | 2 |
