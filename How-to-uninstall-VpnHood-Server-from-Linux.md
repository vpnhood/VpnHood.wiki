If you install the VpnHood Server on Linux by the Installation script, run the following command to uninstall it.

```
systemctl stop VpnHoodServer || true && \
systemctl disable VpnHoodServer || true && \
systemctl daemon-reload && \
rm /etc/systemd/system/VpnHoodServer.service || true && \
rm -rf /opt/VpnHoodServer 
```

