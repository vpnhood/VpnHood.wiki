> **The current version of this page is on the VpnHood website:** [Install VpnHood! SERVER: updates](https://www.vpnhood.com/vpnhood-server/docs/install/#updates), and for Docker, [Run VpnHood! SERVER in Docker: updates](https://www.vpnhood.com/vpnhood-server/docs/docker/#updates), in 13 languages.

VpnHood Auto-Update is crucial to maintaining your server. However, we are very sorry for any inconvenience the auto-updates may cause, and we understand your concern about potential failures resulting from these updates. If you wish to disable automatic updates, run the installation command again, on Linux or Windows, and answer `n` to this question:

```
Keep the server up to date by itself (Y/n)?
```

The installer keeps your answer: the server stays on its version until you run the installation command yourself, and pressing Enter there keeps automatic updates off.

In a script, add `-noautoupdate` to the Linux installation command instead:

```sh
sudo su -c "bash <( wget -qO- https://github.com/vpnhood/VpnHood.App.Server/releases/latest/download/VpnHoodServer-linux.sh) -q -noautoupdate"
```

For the Docker server, set the environment variable `VH_AUTO_UPDATE=0` on its container instead: see [How to run VpnHood Server on Linux using Docker](How-to-run-VpnHood-Server-on-Linux-using-docker#updates).

⚠️ It is essential to consider the implications of disabling automatic updates, as this may lead to various issues due to insufficient resources for maintaining long-term backward compatibility. We believe that it will result in increased service downtime for your clients.

Here are some key points to consider:

* Regular upgrades of VpnHood clients may result in the discontinuation of support for older servers, requiring manual updates for all servers to ensure continued client-server connectivity.
* Disabling updates can lead to challenges in performing large-scale updates in the future, necessitating the manual update of all previous versions sequentially to maintain server data integrity.
* Some updates are critical for ensuring robust server security and safeguarding against evolving cyber threats.
* Discontinuation of support for older servers by the VpnHood Access Manager may lead to significant failures if your services heavily rely on this feature.

We'd like to encourage you to carefully assess the risks associated with disabling automatic updates and consider implementing a comprehensive strategy that balances the need for stability and security with the potential challenges of manual updates.