> **The current version of this page is on the VpnHood website:** [Use a domain name and a trusted certificate](https://www.vpnhood.com/vpnhood-server/docs/domain/), in 13 languages.

The easiest way to use your own domain and certificate is to use [VpnHood! MANAGER](https://github.com/vpnhood/VpnHood/wiki/VpnHood-Manager). It can easily handle certificate and domain configuration and validation.

If you are using the **Built-In File Access Manager** and want to change the domain name manually, follow the steps below.

## Manual approach for the Built-In File Access Manager

### 1. Prepare your certificate

Create or export a `.pfx` certificate for your domain.

Requirements:
- The certificate must contain the private key.
- The file format must be `.pfx`.
- You can use both a self-signed certificate and a valid certificate.

Example domain names:
- `app.example.com`

Pick a name that does not say VPN: apps send it in clear at the start of every connection, where the network can read it.

### 2. Replace the default certificate file

Replace the following file with your own `.pfx` certificate:
- `storage/access/certificates/default.pfx`

### 3. Configure app settings

In your server app settings under `FileAccessManager`, you must configure your certificate password and your host validation preference. 

```json
{
  "FileAccessManager": {
    "SslCertificatesPassword": "your-pfx-password",
    "IsValidHostName": false
  }
}
```

**IsValidHostName**
- `false` (default): The domain name in the certificate does not need to be a real, valid domain, and clients will use the certificate hash inside the token to verify the server instead of DNS and a CA authority.
- `true`: You must point your DNS to the server and have a real, valid certificate from a trusted authority (e.g., Let's Encrypt). Clients will use standard DNS resolution and CA validation to connect.

*Note: The built-in file access manager extracts the hostname directly from your certificate's DNS name. There is no separate property to set the server hostname.*

### 4. Restart the server

After replacing the certificate and updating the settings, restart the server.
The built-in file access manager will load `default.pfx`, read the DNS name from the certificate, and use it as the server host name in the generated tokens.

**Important Note on Token Invalidation:**
Changing the certificate will invalidate all previously generated tokens because the server's identity signature changes. You will need to generate new access tokens for your clients. If you are using a self-signed certificate, it is highly recommended to create one with a long validity period (e.g., 10 or 20 years) to avoid forcing users to replace their tokens frequently.