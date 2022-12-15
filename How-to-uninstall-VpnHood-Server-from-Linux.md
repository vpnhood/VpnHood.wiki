If you install the VpnHood Server on Linux by the Installation script, run the following command to uninstall it.

It doesn't work for **VpnHood Server Docker**.

```
systemctl stop VpnHoodServer || true && \
systemctl disable VpnHoodServer || true && \
systemctl stop VpnHoodUpdater || true && \
systemctl disable VpnHoodUpdater || true && \
systemctl daemon-reload && \
rm /etc/systemd/system/VpnHoodServer.service || true && \
rm /etc/systemd/system/VpnHoodUpdater.service || true && \
rm -rf /opt/VpnHoodServer 
```