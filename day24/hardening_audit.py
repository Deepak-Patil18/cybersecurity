#!/usr/bin/env python3
"""Usage: python3 hardening_audit.py sample_server/   (mini CIS-style audit of sample configuration files)"""
import sys, re, os
base = sys.argv[1]
def read(name): return open(os.path.join(base, name)).read()
def kv(text, sep=r"\s*=\s*|\s+"):
    d = {}
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            parts = re.split(sep, line, maxsplit=1)
            if len(parts) == 2: d[parts[0]] = parts[1].strip()
    return d
 
ssh, ld, sc = kv(read("sshd_config")), kv(read("login.defs")), kv(read("sysctl.conf"))
perms = {l.split()[-1]: l.split()[0] for l in read("permissions.txt").splitlines() if l.strip()}
sudoers, ports = read("sudoers_extract"), read("listening_ports.txt")
num = lambda s, default=0: int(s) if s and s.isdigit() else default
checks = [
 ("H-01", "SSH root login disabled",           "Protect", ssh.get("PermitRootLogin") == "no"),
 ("H-02", "SSH password login disabled (keys only)", "Protect", ssh.get("PasswordAuthentication") == "no"),
 ("H-03", "SSH empty passwords not allowed",   "Protect", ssh.get("PermitEmptyPasswords") == "no"),
 ("H-04", "SSH MaxAuthTries is 4 or less",     "Protect", 0 < num(ssh.get("MaxAuthTries"), 99) <= 4),
 ("H-05", "SSH X11 forwarding disabled",       "Protect", ssh.get("X11Forwarding") == "no"),
 ("H-06", "SSH idle timeout configured",       "Protect", num(ssh.get("ClientAliveInterval")) > 0),
 ("H-07", "Passwords expire within 90 days",   "Protect", 0 < num(ld.get("PASS_MAX_DAYS"), 99999) <= 90),
 ("H-08", "Minimum password age is set",       "Protect", num(ld.get("PASS_MIN_DAYS")) >= 1),
 ("H-09", "IP forwarding disabled",            "Protect", sc.get("net.ipv4.ip_forward") == "0"),
 ("H-10", "ICMP redirects not accepted",       "Protect", sc.get("net.ipv4.conf.all.accept_redirects") == "0"),
 ("H-11", "SYN cookies enabled",               "Protect", sc.get("net.ipv4.tcp_syncookies") == "1"),
 ("H-12", "ASLR fully enabled (value 2)",      "Protect", sc.get("kernel.randomize_va_space") == "2"),
 ("H-13", "No passwordless full sudo",         "Protect", "NOPASSWD: ALL" not in sudoers),
 ("H-14", "/etc/shadow not group/world writable", "Protect", perms.get("/etc/shadow", "")[:10] in ("-rw-r-----", "-rw-------", "----------")),
 ("H-15", "sshd_config readable only by root", "Protect", perms.get("/etc/ssh/sshd_config", "")[:10] == "-rw-------"),
 ("H-16", "No telnet service listening",       "Detect/Protect", "telnet" not in ports and ":23 " not in ports),
]
passed = 0
for cid, desc, func, ok in checks:
    passed += ok
    print(f"[{'PASS' if ok else 'FAIL'}] {cid} {desc}  ({func})")
print(f"\nScore: {passed}/{len(checks)} ({100*passed//len(checks)}%)")
