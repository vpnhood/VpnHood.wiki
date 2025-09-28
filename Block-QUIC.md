## Overview
[QUIC](https://en.wikipedia.org/wiki/QUIC) is a modern, UDP-based protocol that is inherently encrypted. Because it runs over UDP, its data stream cannot be extracted or redirected by firewalls or VPNs in the same way as TCP sockets. As a result, many strict firewalls block UDP and QUIC traffic altogether.  

🚀 QUIC is generally a faster and more efficient protocol - as long as the firewall allows it to pass.

## Why This Matters for Cloak Mode
- When an application (e.g., YouTube) connects over QUIC/UDP, there is no TCP-like stream available to parse and redirect as a socket.  
- In this case, **Cloak Mode cannot disguise the stream** and instead falls back to encrypting and encapsulating the traffic as regular IP packets.  
- If an application **sticks to QUIC and does not fall back**, it will **not work at all** with Cloak Mode.  
- Fortunately, many applications (including most browsers and streaming apps) automatically **fall back to TCP** when QUIC is unavailable, which works perfectly with Cloak Mode’s stream-based disguise.  
<img width="600"  alt="Gemini_Generated_Image_wnkfg0wnkfg0wnkf" src="https://github.com/user-attachments/assets/acadc0c1-5b95-47ce-a208-00827330bf40" />


## Recommendation
👉  **If Cloak Mode is enabled** → It is usually better to block QUIC. This forces applications to use TCP, improving both **reliability** and **stealth**.  
👉  **If Cloak Mode is disabled** → There is no strong reason to block QUIC, as normal packet-based VPN tunneling can handle it.  

## Summary
Blocking QUIC ensures that applications fall back to TCP, which is compatible with Cloak Mode’s stream-based design. While most apps gracefully switch to TCP when QUIC is blocked, apps that strictly depend on QUIC will not function under Cloak Mode.  