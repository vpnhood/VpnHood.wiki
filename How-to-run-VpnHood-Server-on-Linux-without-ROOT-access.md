# Linux

## Limitation 
* Without root access, VpnHood can not run on port <= 1024
* Without root access, Ping (Echo) is not supported

## Instruction 
1. Download VpnHoodServer and extract it. [Linux arm64](https://github.com/vpnhood/VpnHood/releases/download/v2.9.370/VpnHoodServer-linux-arm64.tar.gz) or [Linux x64](https://github.com/vpnhood/VpnHood/releases/download/v2.9.370/VpnHoodServer-linux-x64.tar.gz)
2. Go to the VpnHoodServer/<LatestVersion> directory and make the VpnHoodServer file executable
```sh
chmod +x VpnHoodServer
```

3. Start VpnHoodServer
```
./VpnHoodServer
```
4. Generate an access key for your client run by the following command or use [VpnHood Access Server](https://github.com/vpnhood/VpnHood/wiki/VpnHood-Access-Server)
```
./VpnHoodServer gen
```
5. Copy the generated access key, which starts with vh:, and use it in the client app

# Winodws
1. Download VpnHoodServer and extract it [Windows Server x64](https://github.com/vpnhood/VpnHood/releases/download/v2.9.370/VpnHoodServer-win-x64.zip)
2. Go to the VpnHoodServer/<LatestVersion>
3. Start VpnHoodServer
```
./VpnHoodServer
```
4. Generate an access key for your client run by the following command or use [VpnHood Access Server](https://github.com/vpnhood/VpnHood/wiki/VpnHood-Access-Server)
```
./VpnHoodServer gen
```
5. Copy the generated access key, which starts with vh:, and use it in the client app