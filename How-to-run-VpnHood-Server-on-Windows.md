Running the VpnHood Server is so easy! You don't need administrator access or to configure anything like NAT or routes. However, this installation requires you to be an admin; otherwise, you need to download and extract the binary.

* Only x64 is supported for other Windows. Please compile it as a portable version.
* The processor needs SSE4.2 and POPCNT (x86-64-v2), as .NET 11 does, since v9.1.864. Every x64 processor of the last ten years has them, but a VM whose provider gives it a basic virtual processor may not; there the server stops as soon as it starts. Ask the provider to set the CPU type to `host` or `x86-64-v2`.
* Your server must have internet access, and its listening ports should be open on the server's firewall: TCP 443, and the UDP port the server picks at its first start, which its log names
* You don't need a Windows Server; you can run the VpnHood server on any Windows, such as Windows 11 or Windows Server 2016+

**Note**: You can also use **VpnHood Access Server** to install and manage your server with UI. See [VpnHood! MANAGER](https://github.com/vpnhood/VpnHood/wiki/VpnHood-Manager).

**Note**: Use **Powershell** to run the following command as **Administrator**.

## installation
```powershell
[Net.ServicePointManager]::SecurityProtocol = "Tls,Tls11,Tls12"; iwr("https://github.com/vpnhood/VpnHood.App.Server/releases/latest/download/VpnHoodServer-win-x64.ps1") -UseBasicParsing | iex;
```

## Generating an AccessKey
```powershell
CD "$Env:Programfiles\VpnHood\VpnHoodServer";
./vhserver.ps1 gen;
```

Done.

Feel free to ask us any questions in [Discussions](https://github.com/vpnhood/VpnHood/discussions).

