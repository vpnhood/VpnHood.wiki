1. Make sure .NET framework 5 is installed on your machine. You can install .NET 5 Runtime from https://docs.microsoft.com/en-us/dotnet/core/install/linux
2. Download [VpnHoodServer.zip](https://github.com/vpnhood/VpnHood/releases/latest/download/VpnHoodServer.zip) and extract it
3. Go to the VpnHoodServer/lanucher directory
4. Run the following command to un VpnHoodServer
```
dotnet run.dll
```
5. Run the following command to generate an access key for your client
```
dotnet run.dll gen
```
6. Copy the access key started with vh:// and use it in the client app
