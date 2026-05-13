from netmiko import ConnectHandler

#first create the device object using a dictionary
R2 = {
	'device_type': 'cisco_ios',
	'ip': '192.168.1.2',
	'username': 'admin',
	'password': 'pass123',
	'secret': 'pass123'			
}

# part 1 add new code below.
backup_file = input("Enter the name of the backup file to restore: ")
with open(backup_file, 'r') as file:
	backup_config = file.read()


# next establish the ssh connection
net_connect = ConnectHandler(**R2)

# part 2 add new code below.
net_connect.enable()
net_connect.config_mode()

output = net_connect.send_command_timing(backup_config)

print("configuration restored")

net_connect.exit_config_mode()

#finally close the connection
net_connect.disconnect()
