⚠️ **Important:** Before setting up VpnHood with a reverse proxy, check the **service policy** of your reverse proxy provider to ensure VPN traffic is allowed. For most reverse proxy plans, using them for a **small user base** (typically around 50 people or fewer) is generally acceptable.

## Why Use a Reverse Proxy?
A reverse proxy can hide your server’s real IP address, reducing the risk of it being blocked. However:
- Your **domain name** can still be blocked by certain network filters.
- If the reverse proxy’s own IP addresses are blocked, **no clients will be able to connect** to your VpnHood server.

<img width="800" height="149" alt="Untitled_2025-08-12_05-01-27" src="https://github.com/user-attachments/assets/e7ad9446-055a-420b-b874-9a1cfc13c6ac" />

```mermaid
%%{init: {
  'themeVariables': {
    'edgeLabelBackground':'transparent',
    'fontSize': '12px'
  }
}}%%
flowchart LR
    A[VpnHood! Client] <-->|Your Domain<br/>Reserve Proxy IPs| B[Reserve Proxy]
    B <-->|Your Domain<br/>VpnHood Server IP| C[VpnHood! SERVER]
    C <-->|Service<br/>Host IPs| D((Internet))

    %% Box Colors
    style A fill:#d1e7ff,stroke:#0366d6,stroke-width:1px,color:#000
    style B fill:#e6ffe6,stroke:#2e8b57,stroke-width:1px,color:#000
    style C fill:#fff3cd,stroke:#d4a017,stroke-width:1px,color:#000
    style D fill:#f8d7da,stroke:#c82333,stroke-width:1px,color:#000
```

## 1. Purchase a Domain
You will need a domain name to point to your VpnHood server through the reverse proxy.

## 2. Configure Your Reverse Proxy
1. In your reverse proxy service (e.g., Cloudflare), **create a DNS record** that points to your VpnHood server.
   - All DNS `A` (IPv4) or `AAAA` (IPv6) records must point to a **single server** for reverse proxy use.
   - **Do not** configure multiple DNS records for the same domain pointing to different servers.
     - If multiple records exist, requests from the same session may be routed to different servers, causing **unpredictable behavior**.

## 3. Set Up in VpnHood Manager
1. Log in to **VpnHood! MANAGER**.
1. Ensure the server IP you specified in the DNS record has **Listen** set to **Yes**.
1. Go to **Server Farm** and select your **own domain** for the **Access Point Type**.
1. Make sure the certificate gets validated.

## 4. Configure SSL/TLS Certificate
1. In the **SSL/TLS Certificate** section:
   - Choose **Auto-Validate** to let VpnHood automatically obtain a certificate, **OR**
   - Upload/publish a **valid SSL/TLS certificate** for your domain.

✅ After these steps, your VpnHood server will be accessible via the reverse proxy, offering improved privacy and protection from direct server exposure.

ℹ️ **Note:** If your DNS record is set to **Proxy** in the reverse proxy service, all traffic will pass through the proxy and your server IP will remain hidden. If you disable the proxy for that DNS record, the VPN will connect directly to your server without using the reverse proxy.