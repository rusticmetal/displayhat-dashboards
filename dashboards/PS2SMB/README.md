# PS2 Samba Server Dashboard for the Display HAT Mini

This application runs a dashboard that displays the Samba server status and connection information for a PS2 SMB share, to be used directly with a PS2 using Open PS2 Loader: https://github.com/ps2homebrew/Open-PS2-Loader (though this could likely be used with any generic SMB service). It is designed for the Display HAT Mini (although there is a desktop mode), which can be attached to any Pi model with a 40-pin GPIO header layout.

# Input

Since the Display HAT Mini features some programmable buttons, here are what the inputs do:

A - Toggles display visibility and LED on/off

B - Off button (turns off entire device)

X - Restarts the smbd service

Y - Stops the smbd service

# Output

The screen will display your SMB network information and current server status. The LED on the display also corresponds to the server status with the following codes:

GREEN - Running

RED - Stopped (successfully)

OFF - Error (if screen is on)/No power/Screen off

# Considerations

The B button is programmed to turn off the entire device gracefully, change this if you use a dedicated power button.

This dashboard requires sudo privileges while running to manage the smb server. The user in the `dashboard-startup.service` file must be a user with sudo permissions. Running this without sudo privileges will result in the inability to manage the smb server from the display.

This dashboard and server configuration will affect other samba shares on your device.

Your game backups folder for the share must have the correct folder format to work with your games, see https://oplmanager.com/site/.

# Setup

This setup will go through creating a brand new SMB server and share on linux (Raspberry Pi OS), because the dashboard requires the smbd service to function and connect to your PS2. Remember to change the current dashboard in `startup.sh`.

To get this dashboard working, follow the generic dashboard setup (including the startup functionality), then run the following to install the samba server:

```
sudo apt install samba
sudo systemctl enable smbd
sudo systemctl restart smbd
sudo smbpasswd -a raspberrypi #replace 'raspberrypi' with your linux user, and it will prompt you to set a password
sudo smbpasswd -e raspberrypi #replace 'raspberrypi' with your linux user, this just enables the user to access the smb share
```

Depending on your setup (if the PS2 displays share access issues later), you may also need to run this afterwards as well:

```
sudo systemctl enable nmbd
sudo systemctl restart nmbd
```

Remember the password for the share. Now edit `smb.conf` in this directory with `nano /dashboards/PS2SMB/smb.conf` to contain your game backups folder name and raspberry pi username, and run `sudo cp dashboards/PS2SMB/smb.conf /etc/samba/smb.conf` to overwrite samba's config file. 

Warning: This specific configuation will allow writable share access to anyone who can access the Raspberry Pi (including via wifi). This is sometimes useful for copying your game backups from a computer, but if you intend on connecting your raspberry pi to a public network, try appending the following two lines to `smb.conf` under [PS2SMB] before copying it over to make sure that the share can be accessed only via ethernet:

```
interfaces = eth0 #replace this with your network interface if it has a different name
bind interfaces only = yes
```

Finally, restart the smbd service with `sudo systemctl restart smbd`.

<h2> If you are connected to a router</h2>

If your Raspberry Pi is on the same router as your PS2, then you have to reserve a local static IP using your router for it to use. Once set, edit `SMB.py` to contain your newly reserved ip address, smb share name (in square brackets in the smb.conf file), your raspberry pi username, and the default gateway (router's local ip address).

You also need to reserve a static ip on your router for any PS2 you want to connect to the router; make sure this address is not the same as the smb server. After reserving the ip for your PS2, go to OPS2Loader's Network Settings on your PS2 and enter its reserved address there. You can keep this open until the end of the setup.

<h2> If you are connected directly to the PS2</h2>

If your ethernet is directly connected to the PS2, we need to install a dhcp service to use with the network adapter if it isn't already on the device. Run the following:

```
sudo apt install dhcpcd5
sudo systemctl enable dhcpcd
sudo systemctl restart dhcpcd
```

Now edit `/etc/dhcpcd.conf` (which should exist after running the above commands), and append the following values at the end (your static ip can be another address, just make sure to set the same thing for the server address in `SMB.py`):

```
interface eth0
static ip_address=192.168.0.1/24
```

Remember to append these lines; do not delete what is already in `/etc/dhcpcd.conf`. Make sure the interface is the same name as the one connecting to your PS2. Now run `sudo systemctl restart dhcpcd` to save your dhcp configuation.

After that, edit `SMB.py` to contain your newly set ip address, smb share name (in square brackets in the smb.conf file), and your raspberry pi username (the default gateway does not matter).

<h2>Finally</h2>

If all goes well, whenever you plug in your Raspberry Pi, the smb server will start, and you will have: all the information you need to enter into OPS2Loader's Network Settings right on the dashboard, a notice that will tell you the server status of your games, and buttons that will allow you to toggle the server on and off.

If you wish to switch to another dashboard later, you will have to run `sudo systemctl disable smbd` if you want to prevent the smb server from starting up.

Now turn on your PS2, open OPS2Loader and go to the Network Settings if you haven't already. All of the remaining information to enter will be on the dashboard.

<h3>Considerations for Open PS2 Loader's Network Settings</h3>

- Your PS2's ip address type should always be Static

- If you are connected to your router, you should already have filled in your PS2's reserved ip address. If you are connected directly, choose any ip address that is not the smb server's address

- The gateway doesn't matter if you are directly connected to the PS2

- The DNS server usually does not matter, unless you are playing on private servers like https://ps2online.com/. If you want to play online, usually you will have to change your DNS server to theirs in this menu, and you will require a connection to your router

- The dashboard does not display the password that was set for the share

- Remember to explicitly scroll to the end and select 'OK', then 'Save Changes' and reboot afterwards

- Try GUEST as the username and a blank password (or leaving both fields blank) if your share username and password do not work

- If you encounter SMB share access issues after editing config files, try running `sudo systemctl daemon-reload`, then rebooting both the raspberry pi and PS2 

<h3>My Network Settings (Direct Connection, no router)</h3>

![My Network Settings (Direct Connection, no router)](img/networksettings.png)

# Flags

`--debug` Runs in debug mode, which renders the dashboard for computers (development only). Will not work with the display HAT using this setting. Does not read button input in this mode.

# Acknowledgements

Samba setup tutorial: https://www.youtube.com/watch?v=BbuYHC_9LD0

Open PS2 Loader: https://github.com/ps2homebrew/Open-PS2-Loader

The Display HAT Mini and its library are created and owned by Pimoroni. 