You can establish a VphHood client connection with a few line of code.
For more information check [samples](https://github.com/vpnhood/VpnHood/tree/main/Samples).

Please note it is a simplest VpnHood client connection. If you are going to build a VPN application you can use or other nuget packages. for more information Check 
[Vpnhood Nuget Packages](Vpnhood-Nuget-Packages.md).
* [Changelog](https://github.com/vpnhood/VpnHood/blob/main/CHANGELOG.md)

First install following Nuget packages. 

```
PM> Install-Package VpnHood.Client
PM> Install-Package VpnHood.Client.Device.WinDivert
```

Here is all enough to establish a VPN connection.

```c#
        static void Main()
        {
            Console.WriteLine("Hello VpnClient!");

            // clientId should be generated for each client
            var clientId = Guid.Parse("7BD6C156-EEA3-43D5-90AF-B118FE47ED0A");

            // accessKey must obtain from the server
            var accessKey = "Your access code";
            var token = Token.FromAccessKey(accessKey);

            var packetCapture = new WinDivertPacketCapture();
            var vpnHoodClient = new VpnHoodClient(packetCapture, clientId, token, new ClientOptions() {});

            vpnHoodClient.Connect().Wait();
            Console.WriteLine("VpnHood Client Is Running! Open your browser and browse the Internet! Press Ctrl+C to stop.");
            while (vpnHoodClient.State == ClientState.Disposed)
                Thread.Sleep(1000);
        }
```