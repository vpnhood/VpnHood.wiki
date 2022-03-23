# Automatic Installation on Linux
To install VpnHoodServer by docker, you can run the following command. It installs VpnHoodServer and Updater on your docker.

```
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood/releases/latest/download/VpnHoodServer.docker.sh)"
```

To config VpnHood, you can put the configuration files in "/opt/VpnHoodServer.

# Manual Installation

You can install VpnHood Server Docker Image manually from the docker hub by the following command, but in this case, you need to
* Understand how to use docker 
* Create a docker volume for the storage folder or mount it in your OS file system, so you can put VpnHood Server config there.

VpnHoodServer storage in docker is "/app/storage".

Creating the image:
```
docker pull vpnhood/vpnhoodserver:latest
```

Creating the container:
```
docker run --network host --volume /opt/VpnHoodServer:/app/storage --name MyVpnHoodServer -d vpnhood/vpnhoodserver
```

**Note**: VpnHood needs "host network mode" which is not supported on Docker Desktop for Mac, Docker Desktop for Windows, or Docker EE for Windows Server. [More Info about host NetWorking](https://docs.docker.com/network/host/).

So, If you install it by using a bridge network, you can not connect to your VpnHoodServer by UDP, because VpnHoodServer listens to random UDP ports.




