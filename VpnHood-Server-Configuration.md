VpnHood Server does not need many configurations yet! 
You can config the server by putting **"appsettings.json"** in the root folder of VpnHood server beside "publish.json".

If there is no "appsettings.json" file, the default value is shown below will be used.

**appsettings.json**
```json
{
  "RestAccessServer": null,
  "FileAccessServer": {
    "TcpEndPoints": [ "0.0.0.0:443", "[::]:443" ],
    "SslCertificatesPassword": null
  },
  "IsDiagnoseMode": false
}
```
### RestAccessServer
Use this to connect the VpnHood server to an enterprise Access Server. Set it to null to use VpnHood built-in simple file access server. The simple file access server is enough to run a server.\
**Default**: null

### TcpEndPoints
The TCP listening ports on your server. VpnHood server does not require any root or admin access, but listening to the TCP/IP port numbers below 1024 are special and normal users are not allowed to run on some servers.\
**Default**: [ "0.0.0.0:443", "[::]:443" ]

### SslCertificatesPassword
VpnHood generated a random self-singed certificate with the name of "default.pfx". You need to specify its password here if you changed it with a password-protected pfx.\
**Default**: null

### IsDiagnoseMode
Must be true to log some packet deep level logging. It puts much overhead on your machine if you set it to true.\
**Default**: false