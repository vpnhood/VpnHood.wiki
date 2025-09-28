QUIC is a modern, UDP-based protocol that is encrypted by design. Because it runs over UDP, its data stream cannot be extracted or redirected by firewalls or VPNs in the same way as TCP sockets. As a result, many strict firewalls block UDP and QUIC traffic altogether.

Why this matters for Cloak Mode

When an application (e.g., YouTube) connects over QUIC/UDP, there is no TCP-like stream available to parse and redirect as a socket.

In this case, Cloak Mode cannot disguise the stream and instead falls back to encrypting and encapsulating the traffic as regular IP packets.

If an application only supports QUIC and refuses to fall back, it will not work at all under Cloak Mode.

Fortunately, many applications (including most browsers and streaming apps) automatically fall back to standard TCP when QUIC is unavailable, which works perfectly with Cloak Mode’s stream-based disguise.

Recommendation

If Cloak Mode is enabled → It is usually better to drop QUIC to improve reliability and stealth.

If Cloak Mode is disabled → There is no strong reason to block QUIC.