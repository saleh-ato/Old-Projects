This repository contains three network attack scripts designed for SYN flood and ping flood testing using different languages and methods. Use them responsibly and only on authorized systems.

### Scripts Included

**1. Perl Raw Socket SYN Flood Script**  
- Sends TCP SYN packets using raw sockets on Linux.  
- Parameters: source IP, source port, destination IP, destination port.  
- Continuously floods target with SYN packets.  
- Demonstrates low-level packet crafting with Perl.

**2. Python SYN Flood Tool (Using Scapy)**  
- Sends specified number of TCP SYN packets to a target IP and port.  
- Source IPs are randomized in each packet for spoofing.  
- Simple CLI interface for target and count input.  
- Uses Scapy Python library for easy packet crafting and sending.

**3. Python SYN and Ping Flooder (Using Scapy)**  
- Sends customizable SYN flood or ICMP ping flood packets.  
- Allows setting number of packets and payload size.  
- Prints summary of packets sent.  
- Suitable for stress testing networks or hosts.

### Usage Guidelines

- Ensure you have permission before running these scripts against any network or system.  
- Have administrative/root privileges to send raw packets (especially with raw sockets).  
- Install dependencies like `scapy` for Python scripts (`pip install scapy`).  
- Use responsibly for testing and educational purposes only.

### Example Python Dependencies Installation

```bash
pip install scapy
```

### Running

- **Perl script:**  
  `perl syn_flood.pl <source_ip> <source_port> <target_ip> <target_port>`

- **Python SYN flood (EmreOvunc):**  
  `python syn_flood.py` and follow prompts.

- **Python SYN/Ping flood:**  
  Run script directly; configure IP, port, count in the script variables before execution.

***

Would you like me to create a formatted Markdown README file including usage examples and warnings?