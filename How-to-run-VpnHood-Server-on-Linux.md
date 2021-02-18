# Root Access
This installation required root access. If you don't have a root access check the following page:
<br/>
[How to run VpnHood Server on Linux without ROOT access](How-to-run-VpnHood-Server-on-Linux-without-ROOT-access)

1. run the following command
```
$ sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood/releases/latest/download/install-linux.sh)"
```

1. Install .NET5 Runtime:   https://docs.microsoft.com/en-us/dotnet/core/install/linux
2. Download [VpnHoodServer.zip](https://github.com/vpnhood/VpnHood/releases/latest/download/VpnHoodServer.zip) and extract it
3. Go to the latest version (1.x.x) and execute: 
```
sudo dotnet /opt/VpnHoodServer/VpnHoodServer.dll gen
```

