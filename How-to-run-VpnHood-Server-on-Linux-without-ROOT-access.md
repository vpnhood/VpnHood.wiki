1. Make sure .NET runtime is installed on your machine. You can install the required .NET Runtime from https://docs.microsoft.com/en-us/dotnet/core/install/linux
2. Download [VpnHoodServer.zip](https://github.com/vpnhood/VpnHood/releases/latest/download/VpnHoodServer.zip) and extract it
3. Go to the VpnHoodServer/lanucher directory
4. Start VpnHoodServer by the following Bash command to 
```
dotnet run.dll
```
5. Generate an access key for your client run by the following Bash command 
```
dotnet run.dll gen
```
6. Copy the access key started with vh:// and use it in the client app
