> **The current version of this page is on the VpnHood website:** [Put your server behind a reverse proxy](https://www.vpnhood.com/vpnhood-server/docs/reverse-proxy/), in 13 languages.

⚠️ **Important:** Before setting up VpnHood with a reverse proxy, check the **service policy** of your reverse proxy provider to ensure VPN traffic is allowed. For most reverse proxy plans, using them for a **small user base** (typically around 50 people or fewer) is generally acceptable.

## Why Use a Reverse Proxy?
A network that blocks your server's IP address cannot stop apps that do not connect to it. Behind a reverse proxy such as Cloudflare, apps look up your domain, connect to the proxy, and the proxy passes the connection on to your server. VpnHood! CLIENT carries its traffic over WebSocket, so any reverse proxy that passes WebSocket on, and reaches your server over TLS, can carry it. However:
- Your **domain name** can still be blocked by certain network filters, and apps look it up through the network's DNS before they connect. If the network blocks or falsifies the answer, apps fall back to the IP addresses in their key, so a key that carries only the domain cannot connect.
- If the reverse proxy's own IP addresses are blocked, **no clients will be able to connect** through it.
- Connections through the proxy use **TCP only**: your server does not offer its UDP and QUIC ports to apps that come through it.
- The reverse proxy **decrypts the connection** and encrypts it again toward your server, as it does for any website it serves. So it sees what is inside the tunnel, just as your server does: where your users connect, and anything they send unencrypted (their HTTPS stays encrypted). Use a reverse proxy you trust.

![Your users' apps reach a reverse proxy such as Cloudflare through your domain, app.example.com, and the proxy passes the connection on to your server. The direct route to your server's IP address, 203.0.113.10, is blocked.](https://github.com/vpnhood/VpnHood/wiki/images/reverse-proxy.webp)

## 1. Get a Domain and a Trusted Certificate
You need a domain (or a subdomain) whose DNS is at your reverse proxy, and your server must use a certificate for it from a certificate authority: apps look the domain up only if their key carries it as a trusted name. Do this while the domain's DNS record still points **straight at the server** (**DNS only** in Cloudflare).

**On a managed server (VpnHood! MANAGER)**
1. Open **Server Farms** and then your farm. Under **SSL / TLS Certificates**, select **Add**, enter your domain as **Domain Name**, and select **Create**.
1. Edit **Signing** and choose **AutoSign**. MANAGER asks Let's Encrypt for a certificate, which checks the domain through your server on TCP port **80**. Wait until **Signature** reads **CA Signed**.
1. Edit **Visibility** and choose **PublicInToken**, so every key of the farm carries the domain.

**On a standalone server**
1. Put a certificate for the domain from a certificate authority, as a PFX file with its private key, in place of `/opt/VpnHoodServer/storage/access/certificates/default.pfx`.
1. In `/opt/VpnHoodServer/storage/appsettings.json`, under `FileAccessManager`, set `SslCertificatesPassword` to the file's password and `IsValidHostName` to `true`, then restart the server.
1. Keys made before the change stop working: print each of them again with `sudo /opt/VpnHoodServer/vhserver print <key-id>` and give your users the new key. A key's ID is the name of its file in `/opt/VpnHoodServer/storage/access`, without `.token2`.

## 2. Configure Your Reverse Proxy
1. In your reverse proxy service (e.g., Cloudflare), set the DNS `A` (IPv4) and `AAAA` (IPv6) records that point to your VpnHood server to **Proxied**.
   - All DNS records of the domain must point to a **single server**.
   - **Do not** configure multiple DNS records for the same domain pointing to different servers.
     - If multiple records exist, requests from the same session may be routed to different servers, causing **unpredictable behavior**.
1. In Cloudflare, under **SSL/TLS**, set the encryption mode to **Full (strict)**. In **Flexible** mode, Cloudflare would reach your server over plain HTTP, which the server does not accept.
1. Keep the server listening on TCP port **443**, or on another HTTPS port Cloudflare passes on: 2053, 2083, 2087, 2096 or 8443.
1. On a managed server, leave Cloudflare's **Always Use HTTPS** off: MANAGER renews the certificate over plain HTTP on port 80, through the domain, and a redirect to HTTPS makes the renewal fail.

## 3. Decide Whether the Keys Carry Your Server's IP
**On a managed server (VpnHood! MANAGER)**

To send every app through the proxy, open the server and, in its **Access Points**:
1. Turn **Automatic Configuration** off.
1. Edit each address, and set its **Mode** to **Private**.
1. Leave its **Listen** at **Yes**, so the server keeps listening: the proxy still connects to it.

<img src="https://github.com/vpnhood/VpnHood/wiki/images/manager-access-points-proxy.webp" width="600" alt="The Access Points of a server in VpnHood! MANAGER, set for a reverse proxy: Automatic Configuration off (1), and each address with Mode Private (2) and Listen Yes (3)">

The keys then carry only the domain. MANAGER allows keys without an address only while the certificate reads **CA Signed**.
- Apps holding an older key keep using it, and the server's addresses with it: **Push token to clients** sends apps a new key only while one of the farm's servers has a **PublicInToken** address. Copy the new keys from MANAGER and give them to your users.
- If you leave the addresses at **PublicInToken**, they stay in the keys, and apps use them and the proxy alike: the proxy keeps your users connected when an address is blocked.
- The domain leads to one server, so in a farm of several servers, every app that comes through the proxy reaches the same one.

**On a standalone server**
- A standalone server always puts its own addresses in its keys, beside the domain, so apps use them and the proxy alike. The proxy keeps your users connected when an address is blocked, but anyone holding a key can read the address.

✅ After these steps, apps reach your VpnHood server through the reverse proxy, even where its IP address is blocked.

ℹ️ **Note:** If your DNS record is set to **Proxied** in the reverse proxy service, apps that look up your domain reach the proxy, and your server IP stays out of DNS. If you set the record back to **DNS only**, apps that look up the domain connect directly to your server without using the reverse proxy.
