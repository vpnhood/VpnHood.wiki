# Automatic Installation on Linux
To install VpnHoodServer by docker, you can run the following command. It installs VpnHoodServer on your docker; the server updates itself.

```sh
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood.App.Server/releases/latest/download/VpnHoodServer.docker.sh)"
```

You can use the following command to generate an AccessKey if you don't use VpnHood! MANAGER. It runs in the server's own container, so it reads the server's settings:
```sh
docker exec VpnHoodServer /app/vhsupervisor gen
```

To configure VpnHood, you can put the configuration files in "/opt/VpnHoodServer".

## Manage by VpnHood! MANAGER
You can run **VpnHoodServer** as a stand-alone server. However, to take advantage of advanced enterprise features and manage your server through **VpnHood! MANAGER**, follow these steps:

1. Log in to [VpnHood! MANAGER](https://console.vpnhood.com)
1. Go to Servers => Add Server
1. Select "Install Manually by configuring appsettings"
1. Download AppSetting and copy it to "/opt/VpnHoodServer/storage" of your Docker server


# Manual Installation

You can install VpnHood Server Docker Image manually from the Docker Hub by the following command, but in this case, you need to
* Understand how to use Docker 
* Create a Docker volume for the storage folder or mount it in your OS file system to put the VpnHood Server config there.

VpnHoodServer storage in docker is "/app/storage".

Pulling the image:
```sh
docker pull vpnhood/vpnhoodserver:latest
```

Creating the container:
```sh
docker run --network host --volume /opt/VpnHoodServer:/app/storage --name MyVpnHoodServer -d vpnhood/vpnhoodserver
```

👉 **Note:** "host network mode," is not supported on Docker Desktop for Mac, Docker Desktop for Windows, or Docker EE for Windows Server. So, If you install it using a bridge network, you need to configure the UDP and TCP port mapping.
[More Info about host NetWorking](https://docs.docker.com/network/host/).