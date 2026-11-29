#!/bin/bash
# Applies the hardening fixes to the SAMPLE files only (never run against real system files)
# Usage: ./apply_fixes.sh
cd sample_server
sed -i 's/^PermitRootLogin.*/PermitRootLogin no/; s/^PasswordAuthentication.*/PasswordAuthentication no/; s/^MaxAuthTries.*/MaxAuthTries 4/; s/^X11Forwarding.*/X11Forwarding no/; s/^ClientAliveInterval.*/ClientAliveInterval 300/' sshd_config
sed -i 's/^PASS_MAX_DAYS.*/PASS_MAX_DAYS   90/; s/^PASS_MIN_DAYS.*/PASS_MIN_DAYS   1/' login.defs
sed -i 's/^net.ipv4.ip_forward.*/net.ipv4.ip_forward = 0/; s/^net.ipv4.conf.all.accept_redirects.*/net.ipv4.conf.all.accept_redirects = 0/; s/^kernel.randomize_va_space.*/kernel.randomize_va_space = 2/' sysctl.conf
sed -i '/NOPASSWD: ALL/d' sudoers_extract
sed -i 's#^-rw-rw-r-- 1 root shadow#-rw-r----- 1 root shadow#; s#^-rw-r--r-- 1 root root   3200#-rw------- 1 root root   3200#' permissions.txt
sed -i '/telnetd/d' listening_ports.txt
echo "Fixes applied to sample_server/"
#!/bin/bash
# Applies the hardening fixes to the SAMPLE files only (never run against real system files)
cd sample_server
sed -i 's/^PermitRootLogin.*/PermitRootLogin no/; s/^PasswordAuthentication.*/PasswordAuthentication no/; s/^MaxAuthTries.*/MaxAuthTries 4/; s/^X11Forwarding.*/X11Forwarding no/; s/^ClientAliveInterval.*/ClientAliveInterval 300/' sshd_config
sed -i 's/^PASS_MAX_DAYS.*/PASS_MAX_DAYS   90/; s/^PASS_MIN_DAYS.*/PASS_MIN_DAYS   1/' login.defs
sed -i 's/^net.ipv4.ip_forward.*/net.ipv4.ip_forward = 0/; s/^net.ipv4.conf.all.accept_redirects.*/net.ipv4.conf.all.accept_redirects = 0/; s/^kernel.randomize_va_space.*/kernel.randomize_va_space = 2/' sysctl.conf
sed -i '/NOPASSWD: ALL/d' sudoers_extract
sed -i 's#^-rw-rw-r-- 1 root shadow#-rw-r----- 1 root shadow#; s#^-rw-r--r-- 1 root root   3200#-rw------- 1 root root   3200#' permissions.txt
sed -i '/telnetd/d' listening_ports.txt
echo "Fixes applied to sample_server/"
