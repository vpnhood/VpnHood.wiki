VpnHood Server does not need many configurations yet! 
You can config the server by putting **"appsettings.json"** in the root folder of VpnHood server beside "publish.json".

If there is no "appsettings.json" file, the default value is shown below will be used.

**appsettings.json**
```json
{
  "ListenerEndPoint": "0.0.0.0:443",
  "RestBaseUrl": null,
  "RestAuthHeader": null,
  "IsDiagnoseMode": false
}
```
### ListenerEndPoint
The listening port for server. VpnHood server does not require any root or admin access, but listening to the TCP/IP port numbers below 1024 are special and normal users are not allowed to run on some servers.\
**Default**: "0.0.0.0:443"

### RestBaseUrl
The url of AccessServer which provide RestAccessServer. Set it to null to use VpnHood built-in simple file access server. The simple file access server is adequate to run a server.\
**Sample**: "https:://myacceess-server.com/access"\
**Default**: null

### RestAuthHeader
Auth header for the RestAccessServer.\
**Sample**: "Bearer eysxew5346ty..."\
**Default**: null

### IsDiagnoseMode
Must be true to log some packet deep level logging. It puts much overhead on your machine if you set it to true.\
**Default**: false