VpnHood Server does not need many configurations yet! 
You can config the server by putting **"appsettings.json"** in the root folder of the VpnHood server beside "publish.json".

If there is no "appsettings.json" file, the default value is shown below will be used.

**appsettings.json**
```json
{
  "RestAccessServer": null,
  "FileAccessServer": {
    "TcpEndPoints": [ "0.0.0.0:443", "[::]:443" ],
    "SslCertificatesPassword": null,
    "TrackingOptions": {
      "LogLocalPort": false,
      "LogClientIp": false
    },
    "SessionOptions": {
      "Timeout": 600,
      "UdpTimeout": 60,
      "TcpTimeout": 900,
      "IcmpTimeout": 30,
      "MaxDatagramChannelCount": 8,
      "MaxUdpPortCount": 0,
      "TcpBufferSize": 8192
    }
  },
  "IsDiagnoseMode": false
}
```
### RestAccessServer
Use this to connect the VpnHood server to an enterprise Access Server. Please set it to null to use VpnHood's built-in simple file access server. A simple file access server is enough to run a server.\
**Default**: null

## FileAccessServer
### TcpEndPoints
The TCP listening ports on your server. VpnHood server does not require any root or admin access, but listening to the TCP/IP port numbers below 1024 are special and normal users are not allowed to run on some servers.\
**Default**: [ "0.0.0.0:443", "[::]:443" ]

### SslCertificatesPassword
VpnHood generated a random self-signed certificate as "default.pfx". You need to specify its password here if you changed it with a password-protected pfx.\
**Default**: null

## TrackingOptions 
### LogLocalPort
If true, then the VpnHood server logs every local port number opened to the outside world along with the session number.\
**Default**: false

### LogClientIp
If true, then the VpnHood server logs client's IP along with the session number.\
**Default**: false

## SessionOptions
### Timeout
VpnHood server closes idle sessions after this period in seconds.

### UdpTimeout
VpnHood server's internal NAT closes UDP ports to the outside world after this period in seconds. It is the same as ordinary NAT.

### TcpTimeout
VpnHood server closes idle TCP sessions after this period in seconds. Detecting dead TCP connections is a challenging decision; VpnHood uses keep alive for TCP connections and closes the idle TCP connection only if the socket poll returns an error after this period.

### IsDiagnoseMode
It must be true to log some packet deep-level logging. It puts much overhead on your machine if you set it to true.\
**Default**: false