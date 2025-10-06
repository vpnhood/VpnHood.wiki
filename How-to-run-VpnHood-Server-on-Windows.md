Running the VpnHood Server is so easy! You don't need administrator access or to configure anything like NAT or routes. However, this installation requires you to be an admin; otherwise, you need to download and extract the binary.

* Only x64 is supported for other windows. You need to compile it as a portable version.
* Your server must have internet access, and the listening port should be open on the server Firewall
* You don't need a Windows Server, you can run the VpnHood server on any Windows such as Windows 10 or Windows Servers 2016+

**Note**: You can also use **VpnHood Access Server** to install and manage your server with UI. See [VpnHood Access Server](VpnHood-Access-Server).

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

