> **The current version of this page is on the VpnHood website:** [Run VpnHood! SERVER in Docker](https://www.vpnhood.com/vpnhood-server/docs/docker/), in 13 languages.

VpnHood Server runs in Docker as a single container, from the image `vpnhood/vpnhoodserver`. It keeps itself up to date: it checks for a new release when it starts and every 12 hours, and installs it inside the container. Its settings, certificates and tokens are in its storage folder, `/app/storage` in the container.

In Docker, the server serves its clients through its proxy only, without the TUN adapter it uses when installed directly on Linux: a container has no TUN device, and the server's log says so when it starts. For the full server, see [How to run VpnHood Server on Linux](How-to-run-VpnHood-Server-on-Linux).

**On x64, check the processor first**: since v9.1.864 the server needs an x64 processor with SSE4.2 and POPCNT, as .NET 11 does. Some VPS providers hide them behind a basic virtual processor ("Common KVM processor"), where the server stops as soon as it starts. Check the machine with the command below; on "Not supported", ask your provider to set the CPU type to `host` or `x86-64-v2`. ARM64 is not affected. See [System requirements](https://www.vpnhood.com/vpnhood-server/docs/requirements/#processor).
```sh
grep -qw sse4_2 /proc/cpuinfo && grep -qw popcnt /proc/cpuinfo && echo Supported || echo "Not supported"
```

## Install on your server
Run the following command as root (x64 & arm64):

```sh
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood.App.Server/releases/latest/download/VpnHoodServer.docker.sh)"
```

The script asks whether to install Docker. On Ubuntu, Debian and the distributions built on them, it can install Docker and its compose plugin for you; elsewhere, install them first. It saves the compose file as `VpnHoodServer.docker.yml` in the folder you run it from, then starts the server in the container `VpnHoodServer`, on the host's network, with its storage in `/opt/VpnHoodServer/storage`.

The server listens on TCP port 443, and on a UDP port it picks at its first start: its log names that port, and `/opt/VpnHoodServer/storage/access/udp_port` holds it. If a firewall runs on the machine or at your hosting provider, allow both.

### Generate an access key
If you don't use VpnHood! MANAGER, generate an access key with the following command. It runs in the server's container, so it reads the server's settings:

```sh
docker exec VpnHoodServer /app/vhsupervisor gen
```

### Configure the server
Put `appsettings.json` in `/opt/VpnHoodServer/storage`, then restart the server:

```sh
docker restart VpnHoodServer
```

For the settings, see [VpnHood Server Configuration](VpnHood-Server-Configuration).

### Manage it with VpnHood! MANAGER
You can run the server on its own. To manage it with **VpnHood! MANAGER** and use its enterprise features, follow these steps:

1. Log in to [VpnHood! MANAGER](https://console.vpnhood.com)
1. Go to Servers => Add Server
1. Select "Install Manually by configuring appsettings"
1. Download the AppSettings, copy the file to `/opt/VpnHoodServer/storage` on your server, and restart the server: `docker restart VpnHoodServer`

### An install with a VpnHoodUpdater container
Earlier versions of the install command also started a container named `VpnHoodUpdater`, which could not update the server. If `docker ps -a` lists it, run the install command once more: it takes the new image and removes `VpnHoodUpdater`. Your settings and tokens stay in `/opt/VpnHoodServer/storage`.

## Updates
* The server checks for a new release when it starts and every 12 hours, installs it in the container, and restarts into it.
* With each release, it also updates the system libraries it runs on in the container, such as OpenSSL and the root certificates.
* To keep the server on its version, set the environment variable `VH_AUTO_UPDATE=0` on its container. In the compose file, add it under the service's `environment:`.
* A release that needs a newer image is not installed, and the server's log says "Pull the latest image!". Run the install command again; for a container you created yourself, pull the image and create the container again.
* An update stays in its container: a container created again starts from its image's version, and updates itself again.

## Docker-only services
Some services run containers but give you no server of your own. VpnHood Server runs on such a service when:

1. **The service passes TCP to the container as it is.** Clients reach the server on TCP port 443, with the server's own TLS. A service that routes only HTTP or HTTPS, ending the TLS at its own front end, can't carry it.
1. **The server can write `/app/storage`.** It keeps its id and state there, even when VpnHood! MANAGER manages it. A persistent volume at `/app/storage` keeps them across restarts. With a read-only root filesystem, mount a writable volume there: the server then runs but can't update itself, and its log says why.
1. **Without a persistent volume, VpnHood! MANAGER manages the server.** The server's own tokens, made with `gen`, are kept in its storage and would be lost at each restart.

### Settings in an environment variable
Where there is no file to edit, put the settings in the environment variable `VH_APPSETTINGS`: the content of an `appsettings.json`, such as the AppSettings VpnHood! MANAGER gives you. It replaces any `appsettings.json` in the storage. Keep in mind:

* The settings hold secrets, and anyone who can inspect the container, with `docker inspect` for example, can read them.
* In a compose file, write each `$` as `$$`.
* If the value is not valid, the server does not start: it tries again every 10 seconds, and `docker logs` shows why.

Run `gen` and the other commands with `docker exec`, as above, so that they read the same settings.

### Ports and addresses
If clients reach the container at another IP address or port than the one the server listens on, set the address that access keys give them: [How to change VpnHood ServerIp in access key](How-to-change-VpnHood-ServerIp-in-access-key).

UDP is on by default, on a port the server picks at its first start; QUIC is off. They need the service to pass UDP too, and the server to listen on the same port numbers that the service publishes: the server tells its clients its own port numbers. Set those ports in `UdpEndPoints` and `QuicEndPoints`; where the service passes no UDP, turn UDP off with `"UdpEndPoints": []`.

## Install by hand
To create the container yourself:

```sh
docker pull vpnhood/vpnhoodserver:latest
docker run -d --name VpnHoodServer --network host --restart always --stop-timeout 30 \
  --log-opt max-size=10m --log-opt max-file=3 \
  --volume /opt/VpnHoodServer/storage:/app/storage \
  vpnhood/vpnhoodserver:latest
```

This uses the same storage folder as the install command, `/opt/VpnHoodServer/storage`. A container created from an earlier version of this page mounts `/opt/VpnHoodServer` itself: keep that mount when you create it again, or the server won't find its settings and tokens.

To take a newer image, pull it, remove the container with `docker rm -f VpnHoodServer`, and run the same `docker run` again.

👉 **Note:** Where host networking is not available, such as on Docker Desktop, publish the server's ports instead: replace `--network host` with `-p 443:443 -p 5000:5000/udp`, and set `"UdpEndPoints": ["0.0.0.0:5000"]` in the server's settings, so that it listens on the UDP port you publish.

## Remove the server
```sh
docker rm -f VpnHoodServer
```

Remove `VpnHoodUpdater` the same way if an earlier install created it. Your settings and tokens stay in `/opt/VpnHoodServer/storage` for a later install; delete that folder to remove them too.
