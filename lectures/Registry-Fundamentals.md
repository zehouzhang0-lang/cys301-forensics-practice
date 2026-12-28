# Registry Analysis Fundamentals

> 已去除个别设备路径示例。原讲义包括旧版 Windows 情境，实际解释须按镜像版本核对。仅作离线阅读，勿修改注册表。

### `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\OpenSaveMRU`

This key maintains a list of recently opened or saved files via typical Windows Explorer-style common dialog boxes (i.e. Open dialog box and Save dialog box) (Microsoft, 2002). For instance, files (e.g. .txt, .pdf, htm, .jpg) that are recently opened or saved files from within a web browser (including IE and Firefox) are maintained. However, documents that are opened or saved via Microsoft Office programs are not maintained. Subkey * contains the full file path to the 10 most recently opened/saved files. Other subkeys in OpenSaveMRU contain far more entries related to previously opened or saved files (including the 10 most recent ones), which are grouped accordingly to file extension.

### `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\RecentDocs`

This key also maintains list of files recently executed or opened through Windows Explorer. This key corresponds to %USERPROFILE%\Recent (My Recent Documents). The key contains local or network files that are recently opened and only the filename in binary form is stored. It has similar grouping as the previous OpenSaveMRU key, opened files are organized according to file extension under respective subkeys. In addition, the Subkey Folder contains the folder (without drive letter and parent folder) of the recently open files. Subkey NetHood which corresponds to %USERPROFILE%\NetHood , contains only LAN shared folder path (server and folder name) which the file was opened. However, deleting this RentDocs key does not removed the content in both folders %USERPROFILE%\Recent and %USERPROFILE%\NetHood (Honeycutt, 2003, p. 102).

### `HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\`

This key contains network adapter recent settings such as system IP address and default gateway for the respective network adapters. Each GUID subkey refers to a network adapter (AccessData, 2005a). The data is retained even though the network connection is disconnected.

### `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist`

This key contains two GUID subkeys. Each subkey maintains a list of system objects such as program, shortcut, and control panel applets that a user has accessed. The GUID subkey beginning with “5E6” corresponds to IE toolbar, while subkey starting with “750” pertains to Active Desktop.  However, registry values under these subkeys are weakly encrypted using “ROT-13” algorithm which basically substitutes a character with another character 13 position away from it in the ASCII table

Even though each registry value is not associated with specific time and date the event occurred, it could imply suspect has accessed certain file or object. For instance, the existence of an attack tool’s filename on the entries could indicate suspect is trying to execute the malicious tool.

### `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Enum\USBSTOR`

This key acts as a historical inventory of all USB mass storage devices connected to the machine.

Subkey Structure: Devices are organized by Device Class ID, Vendor, Product, and Version.

Serial Numbers: The subkey name typically represents the device’s Unique Serial Number (e.g., 001122334455).

Generated IDs: If the serial number contains an ampersand (&) in the second position (e.g., 100&234...), it indicates the device lacks a unique hardware serial number, and Windows generated a temporary ID based on the port and device characteristics. This is a critical distinction, as a generated ID is not unique to the device and cannot be definitively linked to a specific physical USB stick found in a suspect’s possession.

### `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\NetworkList\Profiles`

Network profiles provide a historical record of every network a device has connected to, effectively maintaining a list of its locations. This artifact is invaluable for proving a suspect was at a specific location (e.g., a coffee shop or a competitor’s office) at a specific time. By correlating the network name (SSID) with DateLastConnected timestamps, investigators can reconstruct the device’s physical journey and identify unauthorized connections to rogue or insecure networks

Forensic Meaning: This key stores a profile for every network (Wi-Fi, Ethernet) the system has connected to.

ProfileName: The SSID (e.g., “Starbucks_WiFi”, “Corp_Secure”).

DateCreated: The timestamp of the first connection to this network.

DateLastConnected: The timestamp of the last connection.

Geolocation: By correlating the SSID with the Wi-Fi access point’s BSSID (MAC address) when available from companion wireless artifacts (and, in some cases, registry signature data), investigators can use public geolocation databases (like Wigle) to physically locate where the computer was at a specific time.

### `HKEY_CURRENT_USER\Software\Microsoft\Internet Explorer\TypedURL`
