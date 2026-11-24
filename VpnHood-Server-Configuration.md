There are several configurations for the VPNHood server. The server uses the default value for any item you remove.
Configure the server by putting **"appsettings.json"** in the VpnHood server's storage folder. The default location of the storage folder is:

* **Linux** > /opt/VpnHoodServer/storage
* **Windows** > C:\Program Files\VpnHood\VpnHoodServer\storage

The server reads the first of these files it finds and uses it whole: **storage/appsettings.json**, otherwise the **appsettings.json** installed next to the server.

The sample below shows each setting with its default value. Copy only the settings you change, and use real values: an address the server cannot read, such as a placeholder, stops it from loading the file.

**appsettings.json**
```json
{
  "LogLevel": "Information",
  "HttpAccessManager": null,
  "FileAccessManager": {
    "ServerTokenUrls": [],
    "HostPort": null,
    "IsValidHostName": false,
    "PublicEndPoints": null,
    "TcpEndPoints": [ "0.0.0.0:443", "[::]:443" ],
    "UdpEndPoints": null,
    "DnsServers": null,
    "SslCertificatesPassword": null,
    "ReplyAccessKey": true,
    "LogAnonymizer": true,
    "Tracking": {
      "TrackClientIp": false,
      "TrackLocalPort": false,
      "TrackDestinationIp": false,
      "TrackDestinationPort": false
    },
    "Session": {
      "Timeout": "00:30:00",
      "UdpTimeout": "00:01:00",
      "TcpIdleTimeout": "01:00:00",
      "IcmpTimeout": "00:00:30",
      "MaxPacketChannelCount": 8,
      "MaxUdpClientCount": 500,
      "MaxIcmpClientCount": 20,
      "TcpKernelBufferSize": null,
      "StreamProxyBufferSize": null,
      "UdpProxyBufferSize": null,
      "UdpChannelBufferSize": null
    },
    "NetFilter": {
      "IncludeLocalNetwork": false,
      "VpnAdapterIncludeIpRanges": ["0.0.0.0/0", "[::]/0"],
      "VpnAdapterExcludeIpRanges": [],
      "IncludeIpRanges": ["0.0.0.0/0", "[::]/0"],
      "ExcludeIpRanges": []
    },
    "Os": {
      "TcpCongestionControl": "bbr",
      "ConnectionTrackingMax": 1048576,
      "ConnectionTrackingTcpIdleTimeout": "01:00:00",
      "SwapMemorySizeMb": null,
      "AddListenerIpsToNetwork": null
    }
  }
}
```
### LogLevel
Minimum log level of the server. It can be Trace, Debug, Information, Warning, and Error. The default is Information.

### HttpAccessManager
Use this to connect the VpnHood server to an enterprise Access Server. Please set it to null to use VpnHood's built-in simple file access server. A simple file access server is enough to run a server.

## FileAccessManager
### ServerTokenUrls
A list of URLs of the recent encrypted server token points to shared server credentials used by multiple clients. Uploading the encrypted server token to this URI is optional, but required if it is set.
The default is an empty list: no URL.

### IsValidHostName
Set to true if the domain is valid, and clients should attempt to retrieve the IP address via DNS.

### HostPort
Used when IsValidHostName is true.
The default is null, and the VpnHood Server tries to find it automatically from TcpEndPoints.

### PublicEndPoints
The server's public TCP endpoint is embedded in the client access token, but it's not required if IsValidHostName is true.
The default is null: the server finds its public IP addresses by itself, through its outgoing traffic, and uses the ports of TcpEndPoints. List real addresses only, such as `["203.0.113.10:443"]`: 0.0.0.0 or [::] here stops the server from starting.

### TcpEndPoints
The TCP listening ports on your server. The VpnHood server does not require root or admin access, but listening to the TCP port below 1024 requires root access.

### UdpEndPoints
The UDP listening ports on your server. The VpnHood server does not require root or admin access, but listening to the UDP port below 1024 requires root access. The default is null: the server listens on the addresses of TcpEndPoints, on a port it picks at its first start and keeps in **storage/access/udp_port**. Port 0, as in `["0.0.0.0:0", "[::]:0"]`, takes that port too. The log names the port at each start. Allow it for UDP in the server's firewall and in your hosting provider's: an app set to UDP gets no traffic through a blocked port. Set `[]` to turn UDP off.
**Note**: The IP address must be the same as TCP. Clients will only receive the port number and use the same IP for TCP.

### DnsServers
The recommended DNS servers for clients. It always adds to your included network range.
Users can override this value only if the server has not excluded the client's DNS servers from its supported network address range.
List IP addresses without a port, such as `["1.1.1.1", "8.8.8.8"]`. The default is Google's DNS servers.

### SslCertificatesPassword
Set the password of "default.pfx" if any.

### ReplyAccessKey
Push the recent client AccessKey to the client if true.

### LogAnonymizer
If true, sensitive information such as IP addresses will be redacted in the log file. The default is true.

## Tracking
### TrackClientIp
If true, the VpnHood server logs the client's IP and the session number.

### TrackLocalPort
If true, the VpnHood server logs every local port number opened to the outside world, along with the session number.

### TrackDestinationIp
If true, then the VpnHood server logs the redacted destination IP requested by the user.

### TrackDestinationPort
If true, then the VpnHood server logs the destination port requested by the user.

## Session
### Timeout
The VpnHood server will close idle sessions after this period.

### UdpTimeout
VpnHood server's internal NAT closes outbound UDP ports. It is the same as ordinary NAT.

### TcpIdleTimeout
The VpnHood server closes a TCP connection it forwards once nothing has passed either way for this period, such as one whose destination never answers, or whose phone changed networks without closing it. The server checks about every 30 seconds. The default is 1 hour, the same as the server's own default for TCP connections through its VPN adapter on Linux (ConnectionTrackingTcpIdleTimeout); a shorter one can cut a phone's push-notification connection, which may stay quiet for nearly half an hour.

It replaces TcpTimeout, which did nothing: a server ignores TcpTimeout, so to keep a time you set there, set it here.

### MaxPacketChannelCount
It limits the maximum number of TCP packet channels a client can access. VpnHood server closes old TCP channels if a VpnHood client requests more. Clients read this value from the server and do not request more TCP packet channels, suppressing their configuration.

**Note**: This value does not affect the use of UdpChannel. There is only one UdpChannel in UDP mode.

### MaxUdpClientCount
It limits the maximum concurrent UDP port from a client. Ordinary users typically need to open more than 100 simultaneous UDP ports, unless they use torrent applications. The default is 500.

### StreamProxyBufferSize
The stream buffer size for every proxy request. Each TCP proxy uses two stream connections. An ordinary user may request about 500 simultaneous stream proxies in a session. The server consumes a significant amount of memory when many users connect to your server, especially if you increase this value. Therefore, the default value is highly recommended. The default is null; a size below 2048 bytes makes every TCP proxy request fail.

### UdpProxyBufferSize
The UDP buffer size for UpdClient. VpnHood server ignores it if the server supports a TUN adapter. It can consume a lot of memory. The default is null.

### UdpChannelBufferSize
UDP buffer size for the UpdClient of the UDP channel. The VpnHood server uses only one channel per server listening IP, so it does not consume a significant amount of memory. The default is null.

### TcpKernelBufferSize
Set null to let the OS decide. Please refer to the following document for additional information.
[TcpClient.SendBufferSize](https://learn.microsoft.com/en-us/dotnet/api/system.net.sockets.tcpclient.sendbuffersize)
[TcpClient.ReceiveBufferSize](https://learn.microsoft.com/en-us/dotnet/api/system.net.sockets.tcpclient.receivebuffersize)


## Os
What the server sets on its machine's operating system. The server applies these on Linux only, and leaves them where the system does not let it change them, such as in a container. A server that runs without admin rights changes none of them. Leaving a setting out gives its default. Setting 0, or "\*" for TcpCongestionControl, puts back the system's own value the server had changed, and so does a restart of the machine, as the server changes only the running system. Older files may keep TcpCongestionControl, SwapMemorySizeMb and AddListenerIpsToNetwork outside this group, where they still work.

### TcpCongestionControl
The TCP congestion control the server sets on the system. Set "\*" to put back the system's own. The default is "bbr".

### ConnectionTrackingMax
The most connections the system tracks at once. The server's NAT needs this tracking, and a full list makes the system drop new connections, the users' and the server's own. The server never lowers the system's own value. Set 0 to put back the system's own. The default is 1048576.

### ConnectionTrackingTcpIdleTimeout
How long the system keeps tracking a TCP connection that sends nothing. Many of a VPN's connections end without a close, for example when a phone changes networks, and Linux's own 5 days fill the list. Set "00:00:00" to put back the system's own. The default is 1 hour.

### SwapMemorySizeMb
The swap the server wants in all, in megabytes. The server's own swap file makes up what the system's other swap lacks. The default is null: the server removes its own swap file.

### AddListenerIpsToNetwork
The network interface the server adds its listening IP addresses to, where the system does not have them yet, such as an extra IP from your hosting provider. Set the interface's name, or "\*" for the first interface. The default is null, which works as "\*".

## NetFilter
### IncludeLocalNetwork
If false, clients cannot reach the server's own addresses or any address that is not public: its loopback, its local network (LAN), its provider's internal network (`100.64.0.0/10`), multicast and the reserved networks. If set to true, all of these requests are routed by the VPN server, so set it only where clients are meant to reach the server's own network.
The default is false.

### VpnAdapterIncludeIpRanges
Filter networks in kernel mode. The format is "x.x.x.x/x" or "x.x.x.x-x.x.x.x".
Filtering in the VPN adapter is faster, but its item number is limited. Too many items will throw an error on clients' devices. Use IncludeIpRanges instead.

### IncludeIpRanges
Filter networks in user mode. The format is "x.x.x.x/x" or "x.x.x.x-x.x.x.x"
Many networks can be set, but it is slower than VpnAdapterIncludeIpRanges.