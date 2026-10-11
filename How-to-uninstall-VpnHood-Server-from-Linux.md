If you install the VpnHood Server on Linux by the Installation script, run the following command to uninstall it.

It doesn't work for **VpnHood Server Docker**.

```
sudo /opt/VpnHoodServer/vhuninstall
```

It keeps the server's settings and access keys in `/opt/VpnHoodServer/storage` for a later install. To remove them too, add `-purge`:

```
sudo /opt/VpnHoodServer/vhuninstall -purge
```

If there is no `/opt/VpnHoodServer/vhuninstall`, the server is older than the uninstaller: update it by running the installation command again, or remove it with the following command, which also deletes its access keys.

```
systemctl stop VpnHoodServer || true && \
systemctl disable VpnHoodServer || true && \
systemctl stop VpnHoodServerUpdater || true && \
systemctl disable VpnHoodServerUpdater || true && \
rm /etc/systemd/system/VpnHoodServer.service || true && \
rm /etc/systemd/system/VpnHoodServerUpdater.service || true && \
systemctl daemon-reload && \
rm -rf /opt/VpnHoodServer
```