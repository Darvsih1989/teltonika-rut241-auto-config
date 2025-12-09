import paramiko
import re


# Device credentials
hostname = '192.168.1.1'  # Replace with your device's IP address
username = 'root'         # Replace with your username
password = 'AbcAbcAbc'  # Replace with your password
# Regular expression for validating an IP address
ip_pattern = re.compile(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$")

# Function to check if the first octet is less than or equal to 10
def is_valid_ip(ip):
    if ip_pattern.match(ip):
        first_octet = int(ip.split('.')[0])
        return first_octet <= 10
    return False

# Function to prompt for a valid LAN IP address
def get_valid_lan_ip():
    while True:
        lan_ip = input("Please Enter LAN IP: ")
        if is_valid_ip(lan_ip):
            print(f"LAN IP entered: {lan_ip}")
            return lan_ip
        else:
            print("Invalid LAN IP address format or the first octet exceeds 10. Please try again.")

# Function to prompt for a valid Local GRE IP address
def get_valid_local_gre_ip():
    while True:
        local_gre = input("Please Enter Local GRE IP: ")
        if is_valid_ip(local_gre):
            print(f"Local GRE IP entered: {local_gre}")
            return local_gre
        else:
            print("Invalid Local GRE IP address format or the first octet exceeds 10. Please try again.")

# Get valid LAN IP and Local GRE IP
lan_ip = get_valid_lan_ip()
local_gre = get_valid_local_gre_ip()


# Split the IP address into its components
octets = local_gre.split('.')
route_ip = f"{octets[0]}.{octets[1]}.0.0"



# New configuration content for each file
configurations = {
    "buttons": """config button
        option min '0'
        option max '5'
        option handler 'reboot'
        option action 'released'

    config button
        option min '6'
        option max '11'
        option handler 'default'
        option action 'released'

    config button
        option min '12'
        option max '20'
        option handler 'firstboot'
        option action 'released'
    """,
    "dhcp": """config dnsmasq
        option domainneeded '1'
        option boguspriv '1'
        option filterwin2k '0'
        option localise_queries '1'
        option rebind_protection '1'
        option rebind_localhost '1'
        option local '/lan/'
        option domain 'lan'
        option expandhosts '1'
        option nonegcache '0'
        option authoritative '1'
        option readethers '1'
        option leasefile '/tmp/dhcp.leases'
        option nonwildcard '1'
        option ednspacket_max '1232'
        option dhcpscript '/usr/sbin/dhcpinfo.sh'
config dhcp 'lan'
        option interface 'lan'
        option start '100'
        option limit '150'
        option leasetime '12h'
        option dhcpv6 'server'
        option ra 'server'
        option ra_slaac '1'
        list ra_flags 'managed-config'
        list ra_flags 'other-config'
        option ignore '1'
        option ignore_ipv6 '1'

""",
    "fstab": """config global
        option anon_swap '0'
        option anon_mount '1'
        option auto_swap '1'
        option auto_mount '1'
        option delay_root '5'
        option check_fs '0'
""",
    "mdcollectd": """config 'mdcollectd' 'config'
        option enabled '1'
        option traffic '0'
        option datalimit '0'
        option sim_switch '0'
        option interval '10'
        list ignore 'lo'
""",
    "ntpserver": """config ntpserver 'general'
        option enabled '0'
""",
    "package_restore": """config package_restore 'package_restore'
        option enabled '1'
""",
    "package_restore": """config package_restore 'package_restore'
        option enabled '1'
root@RUT241:/etc/config# cat profiles

config general 'general'
        option path '/etc/profiles/'
        option profile 'default'

config profile 'default'
        option archive 'default.tar.gz'
        option md5file 'default.md5'
        option id '0'
        option updated '1724924901'

""",
    "sim_switch": """config sim
        option modem '1-1'
        option position '1'
""",
    "telnetd": """config telnetd
        option port     '23'
        option enable   '0'
        option _telnetWanAccess '0'
""",
    "wireless": """
config wifi-device 'radio0'
        option type 'mac80211'
        option channel 'auto'
        option hwmode '11g'
        option path 'platform/10300000.wmac'
        option htmode 'HT20'
        option country 'US'
        option ifname_prefix 'wlan0'

config wifi-iface 'default_radio0'
        option device 'radio0'
        option network 'lan'
        option mode 'ap'
        option ssid 'RUT241_14BC'
        option wifi_id 'wifi0'
        option _device_id '1'
        option encryption 'psk2'
        option key 'Jz42Dqx8'
        option disabled '1'
""",
    "call_utils": """config call 'call'
        option action 'reject'
        option enabled '1'
""",
    "dropbear": """config dropbear
        option PasswordAuth 'on'
        option RootPasswordAuth '1'
        option Port         '22'
        option IdleTimeout '1800'
#       option BannerFile   '/etc/banner'
        option _sshWanAccess '0'
""",
    "iojuggler": """config general
        option enabled '0'
""",
    "multi_wifi": """
config multi_wifi 'general'
        option enabled '0'
        option scan_time '60'
""",
    "openssl": """

config provider 'legacy'
        option enabled '1'
""",
    "periodic_reboot": """
config periodic_reboot 'periodic_reboot
""",
    "quota_limit": """

config interface 'mob1s1a1'
""",
    "simcard": """

config sim
        option modem '1-1'
        option position '1'
        option primary '1'
        option signal_reset_timeout '600'
        option volte 'off'
        option signal_reset_threshold '-90'

config simman
        option free '5'
        option info_modem_id '1-1'

""",
    "uhttpd": """
config uhttpd main
        option listen_http '80'
        option listen_https '443'
        option enable_http '1'
        option enable_https '1'
        option home '/www'
        option rfc1918_filter '1'
        option max_requests '10'
        option max_connections '100'
        option cert '/etc/uhttpd.crt'
        option key '/etc/uhttpd.key'
        option cgi_prefix '/cgi-bin'
        option script_timeout '600'
        option network_timeout '30'
        option http_keepalive '0'
        option tcp_keepalive '5'
        option ubus_prefix '/ubus'
        option no_dirlists '1'
        option _httpWanAccess '0'
        option _httpsWanAccess '0'
        list lua_prefix '/api=/www/cgi-bin/api_dispatcher.lua'
        option index_page 'cgi-bin/index'
        option error_page '/cgi-bin/index'

config uhttpd hotspot
        option listen_http '81'
        option listen_https '444'
        option enablehttp '1'
        option home '/etc/chilli/hotspotlogin'
        option rfc1918_filter '1'
        option max_requests '3'
        option max_connections '100'
        option cert '/etc/uhttpd.crt'
        option key '/etc/uhttpd.key'
        option cgi_prefix '/cgi-bin'
        option script_timeout '600'
        option network_timeout '30'
        option http_keepalive '20'
        option tcp_keepalive '1'
        option no_dirlists '1'
        option disabled '1'

config cert defaults
        option days '730'
        option key_type 'ec'
        option bits '2048'
        option ec_curve 'P-256'
        option country 'LT'
        option state 'Vilnius'
        option location 'Vilnius'
        option commonname 'Teltonika'
""",
    "cli": """
config status 'status'
        option enable '1'
        option port '4200-4220'
        option shell_limit '5'
        option _cliWanAccess '0'
config cli

""",
    "email_to_sms": """
config pop3 'pop3'
        option enabled '0'
        option limit '5'
""",
    "ioman": """
config scheduler_general 'scheduler_general'
        option enabled '0'

config gpio 'din1'
        option direction 'in'
        option bi_dir '0'
        option invert_input '0'
        option debounce_ms '10'

config gpio 'dout1'
        option direction 'out'
        option value '0'
        option bi_dir '0'
""",
    "mwan3": """

config globals 'globals'
        option mmx_mask '0x3F00'
        option rtmon_interval '5'

config policy 'mwan_default'
        list use_member 'mob1s1a1_member_mwan'

config policy 'balance_default'
        list use_member 'mob1s1a1_member_balance'

config rule 'default_rule'
        option dest_ip '0.0.0.0/0'
        option use_policy 'mwan_default'
        option family 'ipv4'

config interface 'mob1s1a1'
        option interval '3'
        option enabled '0'
        option family 'ipv4'

config condition
        option interface 'mob1s1a1'
        option track_method 'ping'
        list track_ip '1.1.1.1'
        list track_ip '8.8.8.8'
        option reliability '1'
        option count '1'
        option timeout '2'
        option down '3'
        option up '3'

config member 'mob1s1a1_member_mwan'
        option interface 'mob1s1a1'
        option metric '3'

config member 'mob1s1a1_member_balance'
        option interface 'mob1s1a1'
        option weight '1'

""",
    "openvpn": """

config webui 'webui'
        option auth_mode 'tls'
""",
    "ping_reboot": """
config ping_reboot
        option enable '0'
        option action '1'
        option time '5'
        option host '8.8.8.8'
        option retry '2'
        option fail_counter '0'
        option packet_size '56'
        option time_out '5'
        option interface '1'
        option stop_action '0'
        option type 'ping'

""",
    "rms_mqtt": """

config rms_mqtt 'rms_mqtt'
        option rms_ip 'rms.teltonika.lt'
        option rms_port '15010'
        option ca_file '/etc/rms_mqtt/ca.crt'
        option cert_file '/etc/rms_mqtt/client.crt'
        option key_file '/etc/rms_mqtt/client.key'
        option rms_keepalive '60'

config rms_connect_mqtt 'rms_connect_mqtt'
        option enable '1'
        option retry '60'
        option port '15009'
        option remote 'rms.teltonika-networks.com'

config rms_connect_timer 'rms_connect_timer'
        option level '3'
        option next_level '1726142929'

config rms_connect_timer 'default'
        option repeat_time '21600'

config rms_connect_timer_level
        option repeat_time '120'
        option whole_time '3600'

config rms_connect_timer_level
        option repeat_time '300'
        option whole_time '3600'

config rms_connect_timer_level
        option repeat_time '600'
        option whole_time '3600'

config rms_connect_timer_level
        option repeat_time '3600'
        option whole_time '1209600'
""",
    "sms_gateway": """

config fwd 'reply'
        option enabled '0'
        option mode 'everyone'
        option delete_sms '0'

config fwd 'to_http'
        option enabled '0'
        option mode 'everyone'
        option every_sms '0'
        option sender_num '0'
        option delete_sms '0'

config fwd 'to_sms'
        option enabled '0'
        option mode 'everyone'
        option every_sms '0'
        option sender_num '0'
        option delete_sms '0'

config fwd 'to_smtp'
        option enabled '0'
        option mode 'everyone'
        option every_sms '0'
        option sender_num '0'
        option delete_sms '0'

""",
    "data_sender": """
config settings 'settings'
        option loglevel '1'
""",
    "ip_blockd": """
config globals 'ip_blockd'
        option max_attempt_count '10'
        option enabled '1'
        option reboot_clear '0'
        option enabled_time_based '1'
""",
    "network": f"""

config interface 'loopback'
        option device 'lo'
        option proto 'static'
        option ipaddr '127.0.0.1'
        option netmask '255.0.0.0'
        option area_type 'lan'

config globals 'globals'
        option ula_prefix 'fd0e:8b07:8913::/48'

config port '_lan1'
        option enabled '1'
        option autoneg 'on'
        option role 'lan'
        option port_num '1'

config port '_wan0'
        option enabled '1'
        option autoneg 'on'
        option role 'wan'
        option port_num '0'

config interface 'ifmirror'
        option disabled '1'
        option proto 'mirror'
        option enable_mirror_tx '0'
        option enable_mirror_rx '0'

config device 'br_lan'
        option name 'br-lan'
        option type 'bridge'
        list ports 'eth0.1'
        option stp '0'

config interface 'lan'
        option device 'br-lan'
        option area_type 'lan'
        option proto 'static'
        option ip6assign '60'
        option igmp_snooping '0'
        option ipaddr {lan_ip}
        option netmask '255.255.255.192'
        option delegate '1'
        option force_link '1'

config switch
        option name 'switch0'
        option reset '1'
        option enable_vlan '1'

config switch_vlan
        option device 'switch0'
        option vlan '1'
        option vid '1'
        option ports '1 6t'

config switch_vlan
        option device 'switch0'
        option vlan '2'
        option vid '2'
        option ports '0 6t'

config interface 'mob1s1a1'
        option proto 'wwan'
        option modem '1-1'
        option metric '3'
        option sim '1'
        option dhcpv6 '0'
        option pdptype 'ipv4v6'
        option method 'nat'
        option auth 'none'
        option area_type 'wan'
        option auto_apn '0'
        option apn 'ZFT.Cashless.VPNLITE'

config interface 'toirn'
        option proto 'gre'
        option mtu '1476'
        option peeraddr '10.17.2.114'
        option keep_alive '0'
        option tunlink 'mob1s1a1_4'
        option ttl '255'

config interface 'toirn_static'
        option device '@toirn'
        option proto 'static'
        option ipaddr {local_gre}
        option netmask '255.255.255.252'

config route '1'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.29.0.0'
        option netmask '255.255.0.0'

config route '2'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.39.0.0'
        option netmask '255.255.0.0'

config route '3'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '192.168.0.0'
        option netmask '255.255.0.0'

config route '4'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '172.16.0.0'
        option netmask '255.255.0.0'

config route '5'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.11.0.0'
        option netmask '255.255.0.0'

config route '6'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.200.0.0'
        option netmask '255.255.0.0'

config route '7'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.7.0.0'
        option netmask '255.255.0.0'

config route '8'
        option dep 'toirn'
        option interface 'toirn_static'
        option target '10.71.0.0'
        option netmask '255.255.0.0'

config route '9'
        option dep 'toirn'
        option interface 'toirn_static'
        option target {route_ip}
        option netmask '255.255.0.0'

""",
    "operctl": """
config dns_list 'dns_list'
        option enabled '1'
        list dns '8.8.8.8'
        list dns '1.1.1.1'
        list dns '208.67.222.222'
        list dns '9.9.9.9'
        list dns '64.6.64.6'
        list dns6 '2001:4860:4860::8888'
        list dns6 '2606:4700:4700::1111'
        list dns6 '2620:119:35::35'
        list dns6 '2620:fe::fe'
        list dns6 '2620:74:1b::1:1'

""",
    "post_get": """
config post_get 'io'
    option enabled '0'
    list allow "io_state"
    list allow "io_type"
    list allow "io_value"
    list allow "io_invert"

config post_get 'mobile'
    option enabled '0'
    list allow 'mobile_data'
    list allow 'mobile_sim_pin'
    list allow 'sms_delete'
    list allow 'sms_list'
    list allow 'sms_read'
    list allow 'sms_send'
    list allow 'sms_total'
""",
    "sms_utils": """

config rule
        option action 'reboot'
        option enabled '1'
        option smstext 'reboot'
        option authorization 'password'
        option allowed_phone 'all'
        option status_sms '1'
        option message 'Router name - %rn; WAN IP - %wi; Data Connection state - %cs; Network type - %ct; Signal Strength - %ss; New FW available - %fs;'
        option to_other_phone '0'

config rule
        option action 'send_status'
        option enabled '1'
        option smstext 'status'
        option authorization 'password'
        option allowed_phone 'all'
        option message 'Router name - %rn; WAN IP - %wi; Data Connection state - %cs; Network type - %ct; Signal Strength - %ss; New FW available - %fs;'
        option to_other_phone '0'

config rule
        option action 'send_status'
        option enabled '1'
        option smstext 'iostatus'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'
        option message 'Input (3) - %g0; Output (4) - %g1;'

config rule
        option action 'io_set'
        option enabled '1'
        option smstext 'ioset'
        option authorization 'password'
        option allowed_phone 'all'
        option value 'on'
        option io 'dout1'

config rule
        option action 'mobile'
        option enabled '1'
        option value 'on'
        option smstext 'mobileon'
        option authorization 'password'
        option allowed_phone 'all'
        option write_mobile '1'
        option to_other_phone '0'

config rule
        option action 'mobile'
        option enabled '1'
        option value 'off'
        option smstext 'mobileoff'
        option authorization 'password'
        option allowed_phone 'all'
        option write_mobile '1'
        option to_other_phone '0'

config rule
        option action 'vpn'
        option enabled '1'
        option value 'on'
        option smstext 'vpnon'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'vpn'
        option enabled '1'
        option value 'off'
        option smstext 'vpnoff'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'vpnstatus'
        option enabled '1'
        option smstext 'vpnstatus'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'change_mobile_settings'
        option enabled '1'
        option smstext 'cellular'
        option authorization 'password'
        option allowed_phone 'all'
        option simcard '1'
        option to_other_phone '0'

config rule
        option action 'list_of_profile'
        option enabled '1'
        option smstext 'profdisp'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'change_profile'
        option enabled '1'
        option smstext 'pr'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'ssh_access'
        option enabled '1'
        option smstext 'sshon'
        option authorization 'password'
        option allowed_phone 'all'
        option ssh_access_enabled '1'
        option ssh_access_remote '1'
        option to_other_phone '0'

config rule
        option action 'ssh_access'
        option enabled '1'
        option smstext 'sshoff'
        option authorization 'password'
        option allowed_phone 'all'
        option ssh_access_enabled '0'
        option ssh_access_remote '0'
        option to_other_phone '0'

config rule
        option action 'web_access'
        option enabled '1'
        option smstext 'webon'
        option authorization 'password'
        option allowed_phone 'all'
        option web_access_enabled '1'
        option webs_access_enabled '1'
        option web_access_http '1'
        option web_access_https '1'
        option to_other_phone '0'

config rule
        option action 'web_access'
        option enabled '1'
        option smstext 'weboff'
        option authorization 'password'
        option allowed_phone 'all'
        option web_access_enabled '0'
        option webs_access_enabled '0'
        option web_access_http '0'
        option web_access_https '0'
        option to_other_phone '0'

config rule
        option action 'firstboot'
        option enabled '1'
        option smstext 'restore'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'fw_upgrade'
        option enabled '1'
        option smstext 'fw_upgrade'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'rms_status'
        option enabled '1'
        option smstext 'rms_status'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'rms_connect'
        option enabled '1'
        option smstext 'rms_connect'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'rms_action'
        option enabled '1'
        option value 'on'
        option smstext 'rms_on'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'rms_action'
        option enabled '1'
        option value 'off'
        option smstext 'rms_off'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'monitoring_status'
        option enabled '1'
        option smstext 'monitoring_status'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'uci'
        option enabled '1'
        option smstext 'uci'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'ip_unblock'
        option enabled '1'
        option smstext 'ip_unblock'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'more'
        option enabled '1'
        option smstext 'more'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'api'
        option enabled '1'
        option smstext 'api'
        option authorization 'password'
        option allowed_phone 'all'

config rule
        option action 'userdefaults'
        option enabled '1'
        option smstext 'userdefaults'
        option authorization 'password'
        option allowed_phone 'all'
        option to_other_phone '0'

config rule
        option action 'wifi'
        option enabled '1'
        option value 'on'
        option smstext 'wifion'
        option authorization 'password'
        option allowed_phone 'all'
        option write_wifi '1'
        option to_other_phone '0'

config rule
        option action 'wifi'
        option enabled '1'
        option value 'off'
        option smstext 'wifioff'
        option authorization 'password'
        option allowed_phone 'all'
        option write_wifi '1'
        option to_other_phone '0'

""",
    "vuci": """

config core 'main'
        option session_timeout '1800'
        option api_session_timeout '300'
        option lang 'en'
        option data_analytics '0'
        option device_identifier 'f22c6b93cfb5153fa1ad05dc644274bf'
        option advanced '1'

config internal 'languages'
        option en 'English'

""",
    "dfota": """

config dfota 'config'
    option notify '1'
""",
    "firewall": """

config defaults '1'
        option flow_offloading '1'
        option syn_flood '1'
        option output 'ACCEPT'
        option input 'ACCEPT'
        option forward 'ACCEPT'

config zone '2'
        option name 'lan'
        list network 'lan'
        option input 'ACCEPT'
        option output 'ACCEPT'
        option forward 'ACCEPT'

config zone '3'
        option name 'wan'
        option output 'ACCEPT'
        option masq '1'
        option mtu_fix '1'
        option network 'mob1s1a1'
        option input 'ACCEPT'
        option forward 'ACCEPT'

config forwarding '4'
        option src 'lan'
        option dest 'wan'

config rule '5'
        option name 'Allow-DHCP-Renew'
        option src 'wan'
        list proto 'udp'
        option dest_port '68'
        option target 'ACCEPT'
        option family 'ipv4'
        option priority '1'

config rule '6'
        option name 'Allow-Ping'
        option src 'wan'
        list proto 'icmp'
        option icmp_type 'echo-request'
        option family 'ipv4'
        option target 'ACCEPT'
        option priority '2'

config rule '7'
        option name 'Allow-IGMP'
        option src 'wan'
        list proto 'igmp'
        option family 'ipv4'
        option target 'ACCEPT'
        option priority '3'

config rule '8'
        option name 'Allow-DHCPv6'
        option src 'wan'
        list proto 'udp'
        option src_ip 'fc00::/6'
        option dest_ip 'fc00::/6'
        option dest_port '546'
        option family 'ipv6'
        option target 'ACCEPT'
        option priority '4'

config rule '9'
        option name 'Allow-MLD'
        option src 'wan'
        list proto 'icmp'
        option src_ip 'fe80::/10'
        list icmp_type '130/0'
        list icmp_type '131/0'
        list icmp_type '132/0'
        list icmp_type '143/0'
        option family 'ipv6'
        option target 'ACCEPT'
        option priority '5'

config rule '10'
        option name 'Allow-ICMPv6-Input'
        option src 'wan'
        list proto 'icmp'
        list icmp_type 'echo-request'
        list icmp_type 'echo-reply'
        list icmp_type 'destination-unreachable'
        list icmp_type 'packet-too-big'
        list icmp_type 'time-exceeded'
        list icmp_type 'bad-header'
        list icmp_type 'unknown-header-type'
        list icmp_type 'router-solicitation'
        list icmp_type 'neighbour-solicitation'
        list icmp_type 'router-advertisement'
        list icmp_type 'neighbour-advertisement'
        option limit '1000/sec'
        option family 'ipv6'
        option target 'ACCEPT'
        option priority '6'

config rule '11'
        option name 'Allow-ICMPv6-Forward'
        option src 'wan'
        option dest '*'
        list proto 'icmp'
        list icmp_type 'echo-request'
        list icmp_type 'echo-reply'
        list icmp_type 'destination-unreachable'
        list icmp_type 'packet-too-big'
        list icmp_type 'time-exceeded'
        list icmp_type 'bad-header'
        list icmp_type 'unknown-header-type'
        option limit '1000/sec'
        option family 'ipv6'
        option target 'ACCEPT'
        option priority '7'

config rule '12'
        option name 'Allow-IPSec-ESP'
        option src 'wan'
        option dest 'lan'
        list proto 'esp'
        option target 'ACCEPT'
        option priority '8'

config rule '13'
        option name 'Allow-ISAKMP'
        option src 'wan'
        option dest 'lan'
        option dest_port '500'
        list proto 'udp'
        option target 'ACCEPT'
        option priority '9'

config include '14'
        option path '/etc/firewall.user'

config rule '15'
        option dest_port '22'
        list proto 'tcp'
        option name 'Enable_SSH_WAN'
        option target 'ACCEPT'
        option src 'wan'
        option priority '10'
        option enabled '1'

config rule '16'
        option dest_port '80'
        list proto 'tcp'
        option name 'Enable_HTTP_WAN'
        option target 'ACCEPT'
        option src 'wan'
        option priority '11'
        option enabled '1'

config rule '17'
        option dest_port '443'
        list proto 'tcp'
        option name 'Enable_HTTPS_WAN'
        option target 'ACCEPT'
        option src 'wan'
        option priority '12'
        option enabled '1'

config rule '18'
        option dest_port '4200-4220'
        list proto 'tcp'
        option name 'Enable_CLI_WAN'
        option target 'ACCEPT'
        option src 'wan'
        option enabled '0'
        option priority '13'

config rule '19'
        option src_port '5353'
        option src 'lan'
        option name 'Allow-mDNS'
        option target 'ACCEPT'
        list dest_ip '224.0.0.251'
        option dest_port '5353'
        list proto 'udp'
        option priority '14'

config include 'pscan'
        option port_scan '0'
        option type 'script'
        option reload '1'
        option path '/usr/bin/attack_prevention'

config zone '20'
        option network 'toirn'
        option name 'gre'
        option device 'gre+'
        option input 'ACCEPT'
        option output 'ACCEPT'
        option forward 'ACCEPT'
        option masq '0'

config forwarding '21'
        option dest 'lan'
        option src 'gre'

config forwarding '22'
        option dest 'gre'
        option src 'lan'

config rule '23'
        option src 'wan'
        option name 'Allow-gre-traffic'
        option target 'ACCEPT'
        option vpn_type 'gre'
        option proto 'gre'
        option family 'ipv4'

""",
    "ipsec": """
config ipsec
        option rtinstall_enabled '1'
        option make_before_break '0'
""",
    "ntpclient": """

config ntpserver '1'
        option hostname '0.openwrt.pool.ntp.org'

config ntpserver '2'
        option hostname '1.openwrt.pool.ntp.org'

config ntpserver '3'
        option hostname '2.openwrt.pool.ntp.org'

config ntpserver '4'
        option hostname '3.openwrt.pool.ntp.org'

config ntpdrift 'ntpdrift'
        option freq '0'

config ntpclient 'ntpclient'
        option enabled '1'
        option interval '86400'
        option zoneName 'Asia/Tehran'

""",
    "overview": """

config overview
        option id 'system'
        option enabled '1'
        option position '1'

config overview
        option id 'mobile'
        option position '2'
        option enabled '1'
        option section_name '1-1'

config overview
        option id 'wireless'
        option position '3'
        option enabled '1'
        option section_name 'default_radio0'

config overview
        option id 'interface'
        option position '4'
        option enabled '1'
        option section_name 'lan'

config overview
        option id 'interface'
        option position '5'
        option enabled '1'
        option section_name 'mob1s1a1'

config overview
        option id 'mobile_data_limit'
        option position '6'
        option enabled '0'
        option section_name 'mob1s1a1'

config overview
        option id 'sms_limit_sim1'
        option position '7'
        option enabled '0'
        option section_name 'cfg01aa0e'

config overview
        option id 'access_control'
        option enabled '0'
        option position '8'

config overview
        option id 'system_events'
        option enabled '1'
        option position '9'

config overview
        option id 'network_events'
        option enabled '1'
        option position '10'

config overview
        option id 'monitoring'
        option enabled '1'
        option position '11'

config overview
        option id 'failover_priority'
        option enabled '1'
        option position '12'

""",
    "rut_fota": """
config rut_fota 'config'
        option enabled '1'
        option notify '1'
        option communication_host 'rut.teltonika.lt'
        option communication_port '5000'
""",
    "system": """

config system 'system'
        option hostname 'RUT241'
        option ttylogin '0'
        option log_buffer_size '128'
        option log_size '200'
        option urandom_seed '0'
        option device_code 'RUT24101XXXX'
        option devicename 'RUT241'
        option device_fw_version 'RUT2M_R_00.07.09'
        option zoneName 'Asia/Tehran'
        option timezone '<+0330>-3:30<+0430>,J79/24,J263/24'

config timeserver 'ntp'
        option zoneName 'UTC'
        option enabled '0'
        option enable_server '0'
        list server '0.pool.ntp.org'
        list server '1.pool.ntp.org'
        list server '2.pool.ntp.org'
        list server '3.pool.ntp.org'

config debug 'debug'
        option sms_utils_debug_level '4'

config remote_logger 'default'

config usbcheck 'usbcheck'
        option path '/sys/bus/usb/drivers/usb/1-1'
        option counter '0'
        option max '3'

config ledman 'ledman'
        option enabled '1'

""",
    "widget": """

config widget
        option id 'mobile'
        option position '1'
        option enabled '1'
        option section_name '1-1'

config widget
        option id 'system'
        option enabled '1'
        option position '2'

config widget
        option id 'wifi'
        option position '3'
        option enabled '1'
        option section_name 'default_radio0'

config widget
        option id 'rms'
        option enabled '1'
        option position '4'

config widget
        option id 'ports'
        option enabled '1'
        option position '5'

"""
}



try:
    # Create an SSH client
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    # Connect to the device
    client.connect(hostname, username=username, password=password)

    for config_file, config_content in configurations.items():
        # Command to replace the existing configuration
        command = f'echo "{config_content}" > /etc/config/{config_file}'

        # Execute the command
        stdin, stdout, stderr = client.exec_command(command)

        # Read the output and errors
        output = stdout.read().decode()
        errors = stderr.read().decode()

        if output:
            print(f"Output for {config_file}:", output)
        if errors:
            print(f"Errors for {config_file}:", errors)

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    # Close the SSH connection
    client.close()




