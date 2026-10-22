> **The current version of this page is on the VpnHood website:** [Install VpnHood! SERVER](https://www.vpnhood.com/vpnhood-server/docs/install/), in 13 languages.

This installation required root access. If you don't have root access, check the following page:
<br/>
[How to run VpnHood Server on Linux without ROOT access](How-to-run-VpnHood-Server-on-Linux-without-ROOT-access)

**Note**: You can also use **VpnHood Access Server** to install and manage your server with a UI. See [VpnHood! MANAGER](VpnHood-Manager).

## Run the following Bash command (x64 & arm64)
```
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood.App.Server/releases/latest/download/VpnHoodServer-linux.sh)"
```

## Run the following command to generate an access key
```
sudo /opt/VpnHoodServer/vhserver gen
```

## Start / Stop by Service
When the installation script asks "Start the server at boot (Y/n)?", press Enter: the server then runs as the VpnHoodServer service.

```
sudo systemctl stop VpnHoodServer
sudo systemctl start VpnHoodServer
```

## Start / Stop without service
```
sudo /opt/VpnHoodServer/vhserver stop
sudo /opt/VpnHoodServer/vhserver start
```
## Configuration
VpnHood Server runs on port 443 (HTTPS) by default, with no configuration. It also listens on a UDP port it picks at its first start: its log names that port, and `/opt/VpnHoodServer/storage/access/udp_port` holds it. If a firewall runs on the machine or at your hosting provider, allow TCP 443 and that UDP port. For more information, check [VpnHood Server Configuration](VpnHood-Server-Configuration).