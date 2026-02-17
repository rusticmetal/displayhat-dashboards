SMB_IP_ADDRESS = "192.168.0.1" #same address that is in dhcpcd.conf (not including the subnet), this should always be static

#set these to the share and user in smb.conf
SHARE_NAME = "PS2SMB"
USERNAME = "raspberrypi"

#set this to your router's ip address if your PS2 is connected to your router
DEFAULT_GATEWAY = "0.0.0.0"

#these usually should not be changed
SUBNET_MASK = "255.255.255.0"
PORT = "445"