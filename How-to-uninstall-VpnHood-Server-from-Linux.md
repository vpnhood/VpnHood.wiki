```
systemctl stop VpnHoodServer && \
systemctl disable VpnHoodServer && \
systemctl daemon-reload && \
rm /etc/systemd/system/VpnHoodServer.service && \
rm -rf /opt/VpnHoodServer 
```
