#!/bin/bash
# Creates a deliberately WEAK sample server configuration in ./sample_server (fictional)
# Usage: ./make_configs.sh
mkdir -p sample_server && cd sample_server
cat > sshd_config << 'EOF'
Port 22
PermitRootLogin yes
PasswordAuthentication yes
PermitEmptyPasswords no
MaxAuthTries 6
X11Forwarding yes
ClientAliveInterval 0
EOF
cat > login.defs << 'EOF'
PASS_MAX_DAYS   99999
PASS_MIN_DAYS   0
PASS_WARN_AGE   7
EOF
cat > sysctl.conf << 'EOF'
net.ipv4.ip_forward = 1
net.ipv4.conf.all.accept_redirects = 1
net.ipv4.tcp_syncookies = 1
kernel.randomize_va_space = 0
EOF
cat > sudoers_extract << 'EOF'
root    ALL=(ALL:ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
deploy  ALL=(ALL) NOPASSWD: ALL
EOF
cat > permissions.txt << 'EOF'
-rw-r--r-- 1 root root   1840 Oct 20 09:12 /etc/passwd
-rw-rw-r-- 1 root shadow  980 Oct 20 09:12 /etc/shadow
-rw-r--r-- 1 root root   3200 Oct 20 09:12 /etc/ssh/sshd_config
EOF
cat > listening_ports.txt << 'EOF'
tcp   LISTEN 0.0.0.0:22     sshd
tcp   LISTEN 0.0.0.0:23     telnetd
tcp   LISTEN 0.0.0.0:80     apache2
tcp   LISTEN 127.0.0.1:3306 mysqld
EOF
echo "Created sample_server/ with 6 files"
#!/bin/bash
# Creates a deliberately WEAK sample server configuration in ./sample_server (fictional)
mkdir -p sample_server && cd sample_server
cat > sshd_config << 'EOF'
Port 22
PermitRootLogin yes
PasswordAuthentication yes
PermitEmptyPasswords no
MaxAuthTries 6
X11Forwarding yes
ClientAliveInterval 0
EOF
cat > login.defs << 'EOF'
PASS_MAX_DAYS   99999
PASS_MIN_DAYS   0
PASS_WARN_AGE   7
EOF
cat > sysctl.conf << 'EOF'
net.ipv4.ip_forward = 1
net.ipv4.conf.all.accept_redirects = 1
net.ipv4.tcp_syncookies = 1
kernel.randomize_va_space = 0
EOF
cat > sudoers_extract << 'EOF'
root    ALL=(ALL:ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
deploy  ALL=(ALL) NOPASSWD: ALL
EOF
cat > permissions.txt << 'EOF'
-rw-r--r-- 1 root root   1840 Oct 20 09:12 /etc/passwd
-rw-rw-r-- 1 root shadow  980 Oct 20 09:12 /etc/shadow
-rw-r--r-- 1 root root   3200 Oct 20 09:12 /etc/ssh/sshd_config
EOF
cat > listening_ports.txt << 'EOF'
tcp   LISTEN 0.0.0.0:22     sshd
tcp   LISTEN 0.0.0.0:23     telnetd
tcp   LISTEN 0.0.0.0:80     apache2
tcp   LISTEN 127.0.0.1:3306 mysqld
EOF
echo "Created sample_server/ with 6 files"
