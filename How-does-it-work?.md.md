# How Does VpnHood work?
VpnHood is a hybrid VPN, captures all packets throw a packet filter driver, same as many other VPNs but establish connections like a socks proxy without any fingerprint.

![VpnHood TcpProxy Diagram](https://github.com/vpnhood/VpnHood/wiki/images/TcpProxyDiagram.png)

*To improve performance and power usage, just the header (TLS Hello) of an original TCP stream is encrypted if it is already a TLS stream. 