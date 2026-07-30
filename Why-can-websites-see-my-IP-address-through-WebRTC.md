## Introduction
Some websites, such as [BrowserScan WebRTC Test](https://www.browserscan.net/webrtc), can show one of your device's own IP addresses even while you are connected to a VPN — especially after you allow the site to use your **microphone or camera**. Seeing this is alarming, but in almost every case it is **not a VPN leak**, and it happens with every VPN on the market, not just VpnHood. This page explains what is going on, which addresses are actually at risk, and how to stop it.

## What is WebRTC?
WebRTC is a technology built into every modern browser (Chrome, Edge, Firefox, Brave, ...) that lets websites make direct voice, video, and data connections — it is what powers browser-based calls like Google Meet. To connect two devices directly, WebRTC collects a list of your device's network addresses, called *candidates*, and shares them with the website.

## Why does this happen?
There are two completely different ways WebRTC can reveal an address, and it is important to know which one you are looking at:

### 1. Local addresses — read directly from Windows, without sending anything
When a website asks WebRTC for candidates, your browser reads the list of network adapters **directly from Windows** and hands their addresses to the website. **No network traffic is sent** — nothing travels through your internet connection, so there is nothing a VPN can intercept, redirect, or hide. It is the same as an app looking at your Windows network settings.

Normally, browsers protect you here: the addresses are masked as anonymous names ending in `.local`. **But once you grant a site microphone or camera permission, the browser removes this mask on purpose** (so that calls can connect reliably) and gives the site your real adapter addresses. This is standard browser behavior defined by the WebRTC specification — it is not a bug in your VPN.

### 2. Public address — discovered by sending traffic (STUN)
WebRTC also sends a small test packet to a "STUN" server on the internet and asks "what address do you see me from?". This **is** real traffic, so it **does** go through the VPN. While you are connected with VpnHood, this test shows the **VPN server's address** — which is exactly what should happen.

## Which address is the site showing you?
Look carefully at the address the test displays:

| Address you see | What it is | Is it a problem? |
|---|---|---|
| `192.168.x.x`, `10.x.x.x`, `172.16–31.x.x` | Your private home-network address | No. Millions of homes use the same addresses; it does not identify you on the internet. |
| The VPN adapter's own address | VpnHood's virtual network adapter | No. It is part of the tunnel itself. |
| An IPv6 address starting with `2...` | Your **real public IPv6 address**, read from your network adapter | This is the one to care about. See below. |
| Your real public **IPv4** address while connected | A genuine tunnel leak | Should not happen — see "Still seeing your real public IPv4?" below. |

### Why IPv6 is the sensitive case
IPv4 home networks sit behind a router (NAT), so the address on your PC is only the harmless private one. **IPv6 works differently: your network adapter carries your real, public IPv6 address directly.** VpnHood can block IPv6 *traffic* from leaving outside the tunnel (and does so by default), but no VPN can remove the address from your Windows network adapter — and the browser reads the address itself, not the traffic. That is how a site can display your real IPv6 address even though not a single packet escaped the VPN.

## The workarounds
Because the disclosure happens *inside the browser*, the fix is in the browser:

### Easiest: don't grant microphone/camera access
Only allow microphone or camera for sites you actually call from (e.g., meet.google.com). Without that permission, the browser keeps the addresses masked as anonymous `.local` names. To review what you have already allowed in Chrome/Edge: **Settings → Privacy and security → Site settings → Microphone / Camera**.

### Chrome and Edge: use an extension
Install a WebRTC-limiting extension such as **WebRTC Leak Prevent**, or use **uBlock Origin** and enable *"Prevent WebRTC from leaking local IP addresses"* in its settings. These switch the browser to only use the default network route — while VpnHood is connected, that is the VPN adapter, so websites only ever see tunnel addresses, even with microphone access granted.

### Firefox: built-in setting
Type `about:config` in the address bar and set:
* `media.peerconnection.ice.default_address_only` → `true` (recommended — keeps calls working, hides other adapters), or
* `media.peerconnection.enabled` → `false` (turns WebRTC off completely; browser calls will stop working).

### Brave: built-in setting
**Settings → Privacy and security → WebRTC IP handling policy** → choose **"Default public interface only"** or **"Disable non-proxied UDP"**.

### Last resort: disable IPv6 on your network adapter
If you only worry about the IPv6 address and cannot change the browser, you can untick **Internet Protocol Version 6 (TCP/IPv6)** in the adapter's properties (**Windows Settings → Network & internet → Advanced network settings → your adapter → Edit / More adapter options**). This removes the address entirely, but also disables IPv6 for the whole system, so treat it as a last resort.

## Still seeing your real public IPv4?
If the test shows your real **public IPv4** address *while VpnHood is connected*, that is a different situation — real traffic escaped the tunnel. Check the following:
* **Split Tunneling**: an app, country, or IP rule may be routing the browser (or the STUN test) outside the VPN. Turning **Allow Split Tunneling** off makes everything stay inside the tunnel.
* **Split IPv6** is set to **Protect** (the default), not *Bypass VPN*.

If it still happens, please [send us a diagnosis report](How-to-send-the-VpnHood-Client-diagnosis-report) so we can investigate.

## Conclusion
A WebRTC test showing a local or IPv6 address after you grant microphone access is the browser handing out your Windows adapter addresses by design — no traffic left the VPN, and no VPN of any brand can prevent it at the network level. Keep microphone/camera permission limited to trusted sites, or apply one of the browser settings above, and the test will show only the VPN's addresses.
