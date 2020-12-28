You can establish a VphHood client connection with a few line of code;

First install following Nugets. 

`
Install-Package VpnHood.Client
Install-Package VpnHood.Client.Device.WinDivert
`

Here is all enough to establish a VPN connection.
`
static void Main()
        {
            Console.WriteLine("Hello VpnClient!");

            // clientId should be generated for each client
            var clientId = Guid.Parse("7BD6C156-EEA3-43D5-90AF-B118FE47ED0A");

            // accessKey must obtain from the server
            string accessKey = "access-key";
            var token = Token.FromAccessKey(accessKey);

            var packetCapture = new WinDivertPacketCapture();
            var vpnHoodClient = new VpnHoodClient(packetCapture, clientId, token, new ClientOptions() {});

            vpnHoodClient.Connect().Wait();
            Console.WriteLine("VpnHood Client Is Running! Open your browser and browse the Internet! Press Ctrl+C to stop.");
            while (vpnHoodClient.State == ClientState.Disposed)
                Thread.Sleep(1000);
        }
`