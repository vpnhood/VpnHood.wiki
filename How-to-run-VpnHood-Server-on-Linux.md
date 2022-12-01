This installation required root access. If you don't have root access check the following page:
<br/>
[How to run VpnHood Server on Linux without ROOT access](How-to-run-VpnHood-Server-on-Linux-without-ROOT-access)

**Note**: You can also use **VpnHood Access Server** to install and manage your server with UI. see [VpnHood Access Server](VpnHood-Access-Server).

## Run the following Bash command
```
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood/releases/download/v2.4.320/VpnHoodServer-linux-x64.sh)"
```
The script asks you for installing .NET Runtime. If you encounter any problem just try to install .NET Runtime manually by the following link: 
<br>
https://docs.microsoft.com/en-us/dotnet/core/install/linux

## Run the following command to generate an access key
```
sudo dotnet /opt/VpnHoodServer/launcher/run.dll gen
```

## Start / Stop by Service
You can start / stop the VpnHoodServer if you choose "Auto Start" in the installation script.

```
sudo systemctl stop VpnHoodServer
sudo systemctl start VpnHoodServer
```

## Start / Stop without service
```
sudo dotnet /opt/VpnHoodServer/launcher/run.dll stop
sudo dotnet /opt/VpnHoodServer/launcher/run.dll start
```
## Configuration
VpnHood Server runs on port 443 (HTTPS) by default without any configuration. For more information check [VpnHood Server Configuration](VpnHood-Server-Configuration).