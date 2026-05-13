# very first time the test in which I copied had a cap F for from
from netmiko import ConnectHandler

#first create the device object using a dictionary
R1 = {
	'device_type': 'cisco_ios',
	'ip': '192.168.1.1',
	'username': 'admin',
	'password': 'pass123',
	'secret': 'cisco'
}

#next establish the SSH connection
net_connect = ConnectHandler(**R1)
net_connect.enable()
cfg = net_connect.send_config_set(["hostname Router1"])

# then send the command and print the output
output = net_connect.send_command('show ip int brief')
output = net_connect.send_command('show arp')
print(output)
verify = net_connect.send_command('show running-config | i hostname')
print(verify)

#line below after loopback had a period and syntax err
config_commands = [
	'int loopback 1',
	'ip add 10.1.1.1 255.255.255.0',
	'description jmrodriguez loopback'
	]
	
sendConfig = net_connect.send_config_set(config_commands)
print("{}\n".format(sendConfig))

# finally close the connection
net_connect.disconnect()

#for router number 2
#first create the device object using a dictionary
R2 = {
	'device_type': 'cisco_ios',
	'ip': '192.168.1.2',
	'username': 'admin',
	'password': 'pass123',
	'secret': 'cisco',
#	'interface fastethernet0/1'
}

#next establish the SSH connection
net_connect = ConnectHandler(**R2)
net_connect.enable()
cfg = net_connect.send_config_set(["hostname R2"])
#cfg1 = net_connect.send_config_set(["interface Fastethernet0/1"])

# then send the command and print the output
output = net_connect.send_command('show ip int brief')
output = net_connect.send_command('show arp')
print(output)
verify = net_connect.send_command('show running-config | i hostname')
print(verify)

#line below after loopback had a period and syntax err
config_commands = [
	'int loopback 1',
	'ip add 10.1.1.1 255.255.255.0',
	'description jmrodriguez loopback on R2'
	]
	
sendConfig = net_connect.send_config_set(config_commands)
print("{}\n".format(sendConfig))

# finally close the connection
net_connect.disconnect()

