```
systemctl stop VpnHoodServer || true && \
systemctl disable VpnHoodServer || true && \
systemctl daemon-reload && \
rm /etc/systemd/system/VpnHoodServer.service || true && \
rm -rf /opt/VpnHoodServer 
```
