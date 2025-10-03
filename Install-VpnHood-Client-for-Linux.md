# VpnHood! CLIENT for Linux (Beta)

**Status:** Beta · **Interface:** Browser only · **CLI:** Not supported yet

The Linux build of VpnHood Client is currently in **beta**. At this time it **does not support command‑line usage**; a **web browser is required** to configure and use the client.



## Quick Install (Latest Release)

Run the following command in your terminal:

```bash
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood/releases/latest/download/VpnHoodClient-linux.sh)"
```

**What this does:**

* Fetches the **latest** Linux installer script from the VpnHood GitHub Releases page.
* Runs the installer as **root** to set up the VpnHood Client and required components.
* Prints a **local URL** for the browser-based interface when installation completes.

> ℹ️ The command uses `wget`. If your system doesn't have it, install it via your distro's package manager (e.g., `apt`, `dnf`, `pacman`).

## Using the Client (Browser UI)

1. **Complete the install** using the command above.
2. When the installer finishes, it will print a **local web address** (URL).
3. **Open that URL in your browser** to access the VpnHood Client.
4. Follow the on‑screen prompts to configure and connect.

> ⚠️ **No CLI control yet.** All configuration and connection steps must be done in the browser UI until command‑line support is added.

## Notes & Limitations

* **Beta quality:** Features may change, and you may encounter bugs.
* **Browser required:** There is **no command‑line interface** at the moment.
* **Permissions:** Installation requires **root** privileges (uses `sudo`).

## Troubleshooting (Basics)

* If no URL is shown at the end of installation, re-run the installer and check the output carefully.
* Ensure your browser can reach the **local address** printed by the installer.
* If your shell blocks process substitution (`<(...)`), run from `bash` or a compatible shell.

## Feedback & Issues

We welcome feedback during beta. Please report problems or suggestions here:

* **GitHub Issues:** [https://github.com/vpnhood/VpnHood/issues/new/choose](https://github.com/vpnhood/VpnHood/issues/new/choose)
