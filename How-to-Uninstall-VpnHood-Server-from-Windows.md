To uninstall the VpnHood Server from Windows, open Settings > Apps > Installed apps, find **VpnHood! SERVER** and choose Uninstall. Or run the following command in Powershell as Administrator.

Note: This method does not apply to the VpnHood Server Docker.

```powershell
& "${env:ProgramFiles}/VpnHood/VpnHoodServer/vhuninstall.ps1"
```

It keeps the server's settings and access keys in `C:\Program Files\VpnHood\VpnHoodServer\storage` for a later install. To remove them too, add `-purge`:

```powershell
& "${env:ProgramFiles}/VpnHood/VpnHoodServer/vhuninstall.ps1" -purge
```

⚠️ With `-purge`, you will lose all the access keys generated via the Built-IN File Access Manager. This action does not affect access keys created using the VpnHood Enterprise Access Manager.

If **VpnHood! SERVER** is not in Installed apps, the server is older than the uninstaller: update it by running the installation command again, or remove it with the following command, which also deletes its access keys.

```powershell
schtasks /End /TN "VpnHoodServer"; schtasks /Delete /F /TN "VpnHoodServer"; schtasks /End /TN "VpnHoodServerUpdater"; schtasks /Delete /F /TN "VpnHoodServerUpdater"; rmdir -Recurse -Force "${env:ProgramFiles}/VpnHood/VpnHoodServer"
```