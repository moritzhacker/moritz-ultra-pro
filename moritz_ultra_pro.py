#!/usr/bin/env python3
# ============================================================
# MORITZ ULTRA PRO v2.0
# TÜM ARAÇLAR TEK TOOL'DA - ÇALIŞAN VERSİYON
# SAHİBE: MORİTZ
# SADECE TEST AMAÇLIDIR!
# ============================================================

import requests
import sys
import time
import os
import socket
import ssl
import re
import subprocess
import json
import threading
import hashlib
import base64
from colorama import Fore, Style, init
from urllib.parse import urlparse, urljoin, parse_qs
from concurrent.futures import ThreadPoolExecutor
import dns.resolver
import whois
import random

init(autoreset=True)

class MoritzUltraPro:
    def __init__(self):
        self.results = []
        self.vuln_count = 0
        self.target_url = ""
        self.target_ip = ""
        self.domain = ""
        self.cookies = {}
        self.sessions = []
        
        # Chrome gibi davran
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        ]
        
        # Chrome headers
        self.headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
            'DNT': '1',
            'Sec-GPC': '1',
            'User-Agent': self.user_agents[0]
        }
        
        # Admin yolları
        self.admin_paths = [
            'admin', 'wp-admin', 'administrator', 'admincp', 'panel',
            'cpanel', 'dashboard', 'login', 'yonetim', 'giris',
            'adminpanel', 'admin-login', 'admin_login', 'webadmin',
            'siteadmin', 'admin/index.php', 'admin/dashboard',
            'controlpanel', 'admin-area', 'adminzone', 'superadmin',
            'management', 'moderator', 'staff', 'backend',
            'backoffice', 'office', 'control', 'sysadmin',
            'admincp.php', 'admin.php', 'login.php', 'panel.php'
        ]
        
        # Subdomain listesi
        self.subdomains = [
            'www', 'mail', 'ftp', 'admin', 'blog', 'forum', 'support',
            'dev', 'test', 'api', 'server', 'panel', 'cpanel', 'webmail',
            'm', 'mobile', 'shop', 'store', 'app', 'backup', 'secure',
            'beta', 'stage', 'dashboard', 'portal', 'cdn', 'static',
            'media', 'files', 'download', 'upload', 'docs', 'wiki',
            'help', 'status', 'info', 'demo', 'alpha', 'cloud'
        ]
        
        # Backup dosyaları
        self.backup_patterns = [
            'backup.zip', 'backup.sql', 'backup.tar', 'backup.gz',
            'db_backup.sql', 'database.sql', 'dump.sql',
            'site_backup.zip', 'site_backup.tar.gz',
            'backup.tar.gz', 'backup.rar', 'backup.7z',
            'wp_backup.zip', 'joomla_backup.zip',
            'config_backup.php', 'old_config.php',
            'bak.sql', 'old.sql', 'temp.sql',
            'db.sql', 'dump.zip', 'backup.old'
        ]
        
        # Dizin listesi
        self.directories = [
            'admin', 'backup', 'config', 'css', 'data', 'download',
            'files', 'images', 'include', 'js', 'lib', 'media',
            'old', 'pages', 'phpmyadmin', 'plugins', 'scripts',
            'temp', 'test', 'tmp', 'upload', 'vendor', 'views',
            'wp-content', 'wp-includes', 'assets', 'dist',
            'public', 'resources', 'storage', 'database'
        ]
        
        # Port listesi
        self.ports = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP',
            53: 'DNS', 80: 'HTTP', 110: 'POP3', 123: 'NTP',
            135: 'RPC', 139: 'NetBIOS', 143: 'IMAP', 443: 'HTTPS',
            445: 'SMB', 465: 'SMTPS', 587: 'SMTP', 993: 'IMAPS',
            995: 'POP3S', 1433: 'MSSQL', 1521: 'Oracle',
            3306: 'MySQL', 3389: 'RDP', 5432: 'PostgreSQL',
            5900: 'VNC', 8080: 'HTTP-Alt', 8443: 'HTTPS-Alt'
        }
        
        # Riskli portlar
        self.risky_ports = [21, 22, 23, 1433, 3306, 3389, 5432, 5900]

    def banner(self):
        os.system('clear')
        print(Fore.RED + """
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║     ███╗   ███╗ ██████╗ ██████╗ ██╗████████╗███████╗            ║
║     ████╗ ████║██╔═══██╗██╔══██╗██║╚══██╔══╝╚══███╔╝            ║
║     ██╔████╔██║██║   ██║██████╔╝██║   ██║    ███╔╝             ║
║     ██║╚██╔╝██║██║   ██║██╔══██╗██║   ██║   ███╔╝              ║
║     ██║ ╚═╝ ██║╚██████╔╝██║  ██║██║   ██║   ███████╗           ║
║     ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝   ╚═╝   ╚══════╝           ║
║                                                                    ║
║              M O R I T Z  U L T R A  P R O                      ║
║                    SAHİBE: MORİTZ                                ║
║              TÜM ARAÇLAR TEK TOOL'DA                           ║
║              SADECE TEST AMAÇLIDIR!                             ║
╚════════════════════════════════════════════════════════════════════╝
        """ + Style.RESET_ALL)
        print(Fore.YELLOW + "⚠️  SADECE KENDİ SİTENDE TEST ET!" + Style.RESET_ALL)
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)

    def get_ip(self, domain):
        """IP adresini bul"""
        try:
            ip = socket.gethostbyname(domain)
            self.target_ip = ip
            return ip
        except:
            return "Bilinmiyor"

    def get_domain(self, url):
        """Domain'i ayıkla"""
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        if domain.startswith('www.'):
            domain = domain[4:]
        return domain

    def random_ua(self):
        """Rastgele User-Agent seç"""
        return random.choice(self.user_agents)

    def update_headers(self):
        """Header'ları güncelle"""
        self.headers['User-Agent'] = self.random_ua()
        return self.headers

    def show_progress(self, current, total, text):
        """İlerleme göster"""
        percentage = int((current / total) * 100)
        bar = '█' * int(percentage / 2) + '░' * (50 - int(percentage / 2))
        print(f"\r{Fore.CYAN}[+] {text} {bar} {percentage}% {current}/{total}" + Style.RESET_ALL, end='')

    # =============================================
    # MODÜL 1: ADMIN PANELİ BULUCU
    # =============================================
    def find_admin(self, url):
        print(Fore.CYAN + "\n🔍 ADMIN PANELİ TARANIYOR..." + Style.RESET_ALL)
        found = []
        total = len(self.admin_paths)
        
        for i, path in enumerate(self.admin_paths):
            self.show_progress(i + 1, total, "Admin Panel")
            
            try:
                test_url = f"{url}/{path}"
                headers = self.update_headers()
                response = requests.get(test_url, headers=headers, timeout=3, verify=False, allow_redirects=True)
                
                if response.status_code == 200:
                    admin_keywords = ['admin', 'login', 'dashboard', 'panel', 'control', 'manage', 'user', 'password']
                    for keyword in admin_keywords:
                        if keyword in response.text.lower():
                            found.append(test_url)
                            print(Fore.RED + f"\n   [!] ADMIN PANELİ: {test_url}")
                            break
                            
                elif response.status_code in [302, 301]:
                    redirect = response.headers.get('Location', '')
                    if 'admin' in redirect.lower() or 'login' in redirect.lower():
                        found.append(test_url)
                        print(Fore.YELLOW + f"\n   [!] YÖNLENDİRME: {test_url} -> {redirect}")
                        
            except:
                pass
        
        self.results.append({'type': 'Admin Panel', 'found': found})
        return found

    # =============================================
    # MODÜL 2: SUBDOMAIN TARAYICI
    # =============================================
    def find_subdomains(self, domain):
        print(Fore.CYAN + f"\n🔍 SUBDOMAIN TARANIYOR: {domain}" + Style.RESET_ALL)
        found = []
        total = len(self.subdomains)
        
        for i, sub in enumerate(self.subdomains):
            self.show_progress(i + 1, total, "Subdomain")
            
            try:
                test_domain = f"{sub}.{domain}"
                ip = socket.gethostbyname(test_domain)
                found.append(test_domain)
                print(Fore.GREEN + f"\n   [✓] {test_domain} -> {ip}")
            except:
                pass
        
        self.results.append({'type': 'Subdomain', 'found': found})
        return found

    # =============================================
    # MODÜL 3: BACKUP DOSYA BULUCU
    # =============================================
    def find_backups(self, url):
        print(Fore.CYAN + "\n🔍 YEDEK DOSYALARI TARANIYOR..." + Style.RESET_ALL)
        found = []
        total = len(self.backup_patterns)
        
        for i, pattern in enumerate(self.backup_patterns):
            self.show_progress(i + 1, total, "Backup")
            
            try:
                test_url = f"{url}/{pattern}"
                headers = self.update_headers()
                response = requests.get(test_url, headers=headers, timeout=3, verify=False)
                
                if response.status_code == 200:
                    found.append(test_url)
                    print(Fore.RED + f"\n   [!] YEDEK DOSYA: {test_url} ({len(response.content)} bytes)")
            except:
                pass
        
        self.results.append({'type': 'Backup Files', 'found': found})
        return found

    # =============================================
    # MODÜL 4: DİZİN TARAYICI
    # =============================================
    def brute_directories(self, url):
        print(Fore.CYAN + "\n🔍 DİZİN TARANIYOR..." + Style.RESET_ALL)
        found = []
        total = len(self.directories)
        
        for i, dir_name in enumerate(self.directories):
            self.show_progress(i + 1, total, "Dizin")
            
            try:
                test_url = f"{url}/{dir_name}"
                headers = self.update_headers()
                response = requests.get(test_url, headers=headers, timeout=3, verify=False)
                
                if response.status_code == 200:
                    found.append(test_url)
                    print(Fore.GREEN + f"\n   [✓] {test_url}")
                elif response.status_code in [301, 302]:
                    found.append(test_url)
                    print(Fore.YELLOW + f"\n   [→] {test_url}")
            except:
                pass
        
        self.results.append({'type': 'Directories', 'found': found})
        return found

    # =============================================
    # MODÜL 5: PORT TARAYICI
    # =============================================
    def scan_ports(self, ip):
        print(Fore.CYAN + f"\n🔍 PORT TARANIYOR: {ip}" + Style.RESET_ALL)
        found = []
        riskli = []
        total = len(self.ports)
        
        for i, (port, service) in enumerate(self.ports.items()):
            self.show_progress(i + 1, total, "Port")
            
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip, port))
                sock.close()
                
                if result == 0:
                    found.append(f"{port} ({service})")
                    print(Fore.GREEN + f"\n   [✓] Port {port} AÇIK - {service}")
                    
                    if port in self.risky_ports:
                        riskli.append(f"{port} ({service})")
                        print(Fore.RED + f"      [!] RİSKLİ PORT!")
            except:
                pass
        
        self.results.append({'type': 'Ports', 'found': found, 'riskli': riskli})
        return found

    # =============================================
    # MODÜL 6: DNS BİLGİ TOPLAYICI
    # =============================================
    def dns_info(self, domain):
        print(Fore.CYAN + f"\n🔍 DNS BİLGİLERİ: {domain}" + Style.RESET_ALL)
        records = {}
        
        dns_types = ['A', 'MX', 'NS', 'TXT', 'CNAME', 'SOA']
        
        for record_type in dns_types:
            try:
                answers = dns.resolver.resolve(domain, record_type)
                records[record_type] = [str(r) for r in answers]
                print(Fore.GREEN + f"   {record_type}: {', '.join(records[record_type])}")
            except:
                print(Fore.YELLOW + f"   {record_type}: Bulunamadı")
                records[record_type] = []
        
        self.results.append({'type': 'DNS', 'records': records})
        return records

    # =============================================
    # MODÜL 7: WHOIS BİLGİSİ
    # =============================================
    def whois_info(self, domain):
        print(Fore.CYAN + f"\n🔍 WHOIS BİLGİLERİ: {domain}" + Style.RESET_ALL)
        
        try:
            w = whois.whois(domain)
            
            print(Fore.GREEN + f"   Domain: {w.domain_name}")
            print(Fore.GREEN + f"   Registrar: {w.registrar}")
            print(Fore.GREEN + f"   Creation: {w.creation_date}")
            print(Fore.GREEN + f"   Expiration: {w.expiration_date}")
            print(Fore.GREEN + f"   Name Servers: {w.name_servers}")
            
            self.results.append({'type': 'WHOIS', 'info': w.__dict__})
            return w
            
        except Exception as e:
            print(Fore.RED + f"   [!] WHOIS hatası: {e}")
            return None

    # =============================================
    # MODÜL 8: SSL SERTİFİKA KONTROLÜ
    # =============================================
    def check_ssl(self, domain):
        print(Fore.CYAN + f"\n🔍 SSL SERTİFİKA KONTROLÜ: {domain}" + Style.RESET_ALL)
        
        try:
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    
                    print(Fore.GREEN + f"   Issuer: {cert.get('issuer', 'Bilinmiyor')}")
                    print(Fore.GREEN + f"   Subject: {cert.get('subject', 'Bilinmiyor')}")
                    print(Fore.GREEN + f"   Expires: {cert.get('notAfter', 'Bilinmiyor')}")
                    
                    self.results.append({'type': 'SSL', 'cert': cert})
                    return cert
                    
        except:
            print(Fore.RED + "   [!] SSL bağlantısı kurulamadı!")
            return None

    # =============================================
    # MODÜL 9: GÜVENLİK HEADER KONTROLÜ
    # =============================================
    def check_headers(self, url):
        print(Fore.CYAN + f"\n🔍 GÜVENLİK HEADER KONTROLÜ: {url}" + Style.RESET_ALL)
        
        try:
            headers = self.update_headers()
            response = requests.get(url, headers=headers, timeout=5, verify=False)
            server_headers = response.headers
            
            security_headers = {
                'X-Frame-Options': 'Clickjacking koruması',
                'X-XSS-Protection': 'XSS koruması',
                'X-Content-Type-Options': 'MIME tür koruması',
                'Content-Security-Policy': 'CSP koruması',
                'Strict-Transport-Security': 'HSTS koruması',
                'Referrer-Policy': 'Referrer koruması',
                'Server': 'Sunucu bilgisi'
            }
            
            found = []
            
            for header, desc in security_headers.items():
                if header in server_headers:
                    print(Fore.GREEN + f"   [✓] {header}: {server_headers[header]}")
                    found.append({header: server_headers[header]})
                else:
                    print(Fore.RED + f"   [✗] {header}: Eksik ({desc})")
            
            self.results.append({'type': 'Headers', 'found': found})
            return server_headers
            
        except Exception as e:
            print(Fore.RED + f"   [!] Hata: {e}")
            return None

    # =============================================
    # MODÜL 10: ROBOTS.TXT ANALİZİ
    # =============================================
    def check_robots(self, url):
        print(Fore.CYAN + f"\n🔍 ROBOTS.TXT KONTROLÜ: {url}/robots.txt" + Style.RESET_ALL)
        
        try:
            headers = self.update_headers()
            response = requests.get(f"{url}/robots.txt", headers=headers, timeout=5, verify=False)
            
            if response.status_code == 200:
                print(Fore.GREEN + "   [✓] robots.txt bulundu!")
                print(Fore.CYAN + "\n   İçerik:")
                lines = response.text.split('\n')
                for line in lines[:20]:
                    print(Fore.YELLOW + f"   {line}")
                
                self.results.append({'type': 'Robots', 'content': response.text})
                return response.text
            else:
                print(Fore.YELLOW + "   [!] robots.txt bulunamadı!")
                return None
                
        except:
            print(Fore.RED + "   [!] robots.txt alınamadı!")
            return None

    # =============================================
    # MODÜL 11: COOKIE ANALİZİ
    # =============================================
    def check_cookies(self, url):
        print(Fore.CYAN + f"\n🍪 COOKIE ANALİZİ: {url}" + Style.RESET_ALL)
        
        try:
            headers = self.update_headers()
            response = requests.get(url, headers=headers, timeout=5, verify=False)
            cookies = response.cookies
            
            if cookies:
                print(Fore.GREEN + f"   [✓] {len(cookies)} cookie bulundu!")
                for cookie in cookies:
                    print(Fore.YELLOW + f"\n   Cookie: {cookie.name}")
                    print(f"      Value: {cookie.value[:20]}...")
                    print(f"      Secure: {cookie.secure}")
                    print(f"      HttpOnly: {cookie.has_nonstandard_attr('HttpOnly')}")
                    
                    if not cookie.secure:
                        print(Fore.RED + "      [!] Secure flag eksik!")
                    if not cookie.has_nonstandard_attr('HttpOnly'):
                        print(Fore.RED + "      [!] HttpOnly flag eksik!")
                
                self.results.append({'type': 'Cookies', 'cookies': [{'name': c.name, 'value': c.value} for c in cookies]})
                return cookies
            else:
                print(Fore.YELLOW + "   [!] Cookie bulunamadı!")
                return None
                
        except Exception as e:
            print(Fore.RED + f"   [!] Hata: {e}")
            return None

    # =============================================
    # MODÜL 12: TAM TARAMA (TÜM MODÜLLER)
    # =============================================
    def full_scan(self, url):
        print(Fore.CYAN + "\n" + "=" * 70 + Style.RESET_ALL)
        print(Fore.RED + "\n🔥 TAM TARAMA BAŞLATILIYOR..." + Style.RESET_ALL)
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)
        
        start_time = time.time()
        self.vuln_count = 0
        
        # URL'yi düzelt
        if not url.startswith('http'):
            url = 'http://' + url
        if url.endswith('/'):
            url = url[:-1]
        
        self.target_url = url
        domain = self.get_domain(url)
        self.domain = domain
        ip = self.get_ip(domain)
        
        print(Fore.YELLOW + f"\n[+] Hedef: {url}")
        print(Fore.YELLOW + f"[+] Domain: {domain}")
        print(Fore.YELLOW + f"[+] IP: {ip}")
        print(Fore.YELLOW + f"[+] Başlangıç: {time.strftime('%H:%M:%S')}")
        print(Fore.CYAN + "-" * 70 + Style.RESET_ALL)
        
        # Tüm modülleri çalıştır
        self.find_admin(url)
        self.find_subdomains(domain)
        self.find_backups(url)
        self.brute_directories(url)
        self.scan_ports(ip)
        self.dns_info(domain)
        self.whois_info(domain)
        self.check_ssl(domain)
        self.check_headers(url)
        self.check_robots(url)
        self.check_cookies(url)
        
        # Sonuçları göster
        elapsed = int(time.time() - start_time)
        self.show_final_results(elapsed)

    # =============================================
    # SONUÇLARI GÖSTER
    # =============================================
    def show_final_results(self, elapsed):
        print(Fore.CYAN + "\n" + "=" * 70 + Style.RESET_ALL)
        print(Fore.RED + "\n📊 TARAMA SONUÇLARI" + Style.RESET_ALL)
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)
        
        print(Fore.YELLOW + f"\n[+] Süre: {elapsed} saniye")
        print(Fore.YELLOW + f"[+] Hedef: {self.target_url}")
        print(Fore.CYAN + "-" * 70 + Style.RESET_ALL)
        
        found_count = 0
        
        for result in self.results:
            if result.get('found') and len(result['found']) > 0:
                found_count += len(result['found'])
        
        if found_count > 0:
            print(Fore.RED + f"\n⚠️ BULUNANLAR: {found_count} adet" + Style.RESET_ALL)
            
            for result in self.results:
                if result.get('found') and len(result['found']) > 0:
                    print(Fore.CYAN + f"\n{result['type']}: {len(result['found'])} adet" + Style.RESET_ALL)
                    for item in result['found'][:5]:
                        print(Fore.GREEN + f"   - {item}" + Style.RESET_ALL)
                    if len(result['found']) > 5:
                        print(Fore.YELLOW + f"   ... ve {len(result['found']) - 5} daha" + Style.RESET_ALL)
        else:
            print(Fore.GREEN + "\n✅ ZAFİYET BULUNAMADI!" + Style.RESET_ALL)
        
        # Rapor kaydet
        self.save_report()
        
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)

    def save_report(self):
        """Rapor kaydet"""
        filename = f"moritz_ultra_scan_{int(time.time())}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("MORITZ ULTRA PRO RAPORU\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"Hedef: {self.target_url}\n")
            f.write(f"Domain: {self.domain}\n")
            f.write(f"IP: {self.target_ip}\n")
            f.write(f"Tarih: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            for result in self.results:
                if result.get('found') and len(result['found']) > 0:
                    f.write(f"\n{result['type']} ({len(result['found'])} adet):\n")
                    f.write("-" * 40 + "\n")
                    for item in result['found']:
                        f.write(f"  - {item}\n")
            
            f.write("\n" + "=" * 70 + "\n")
        
        print(Fore.GREEN + f"\n[+] RAPOR KAYDEDİLDİ: {filename}" + Style.RESET_ALL)

    # =============================================
    # MENÜ
    # =============================================
    def menu(self):
        while True:
            self.banner()
            print("""
╔════════════════════════════════════════════════════════════════════╗
║                         MODÜLLER                                  ║
╠════════════════════════════════════════════════════════════════════╣
║  1. 🔍 ADMIN PANELİ BULUCU                                       ║
║  2. 🔍 SUBDOMAIN TARAYICI                                       ║
║  3. 🔍 BACKUP DOSYA BULUCU                                     ║
║  4. 🔍 DİZİN TARAYICI (Bruteforce)                             ║
║  5. 🔍 PORT TARAYICI                                           ║
║  6. 🔍 DNS BİLGİ TOPLAYICI                                    ║
║  7. 🔍 WHOIS SORGULAMA                                        ║
║  8. 🔍 SSL SERTİFİKA KONTROLÜ                                 ║
║  9. 🔍 GÜVENLİK HEADER KONTROLÜ                               ║
║ 10. 🔍 ROBOTS.TXT ANALİZİ                                     ║
║ 11. 🍪 COOKIE ANALİZİ                                         ║
║ 12. 🔥 TAM TARAMA (TÜM MODÜLLER)                             ║
║ 13. 🚪 ÇIKIŞ                                                  ║
╚════════════════════════════════════════════════════════════════════╝
            """)
            
            choice = input(Fore.GREEN + "🎯 Seçiminiz (1-13): " + Style.RESET_ALL)
            
            if choice == '1':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.find_admin(url)
                
            elif choice == '2':
                domain = input("🌐 Domain: ").strip()
                self.find_subdomains(domain)
                
            elif choice == '3':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.find_backups(url)
                
            elif choice == '4':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.brute_directories(url)
                
            elif choice == '5':
                ip = input("🌐 IP Adresi: ").strip()
                self.scan_ports(ip)
                
            elif choice == '6':
                domain = input("🌐 Domain: ").strip()
                self.dns_info(domain)
                
            elif choice == '7':
                domain = input("🌐 Domain: ").strip()
                self.whois_info(domain)
                
            elif choice == '8':
                domain = input("🌐 Domain: ").strip()
                self.check_ssl(domain)
                
            elif choice == '9':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.check_headers(url)
                
            elif choice == '10':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.check_robots(url)
                
            elif choice == '11':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.check_cookies(url)
                
            elif choice == '12':
                url = input("🌐 Site URL: ").strip()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.full_scan(url)
                
            elif choice == '13':
                print(Fore.RED + "\n👋 MORITZ ULTRA PRO kapatılıyor..." + Style.RESET_ALL)
                break
                
            else:
                print(Fore.RED + "❌ Geçersiz seçim!" + Style.RESET_ALL)
            
            input(Fore.CYAN + "\nDevam etmek için ENTER..." + Style.RESET_ALL)

if __name__ == "__main__":
    try:
        tool = MoritzUltraPro()
        tool.menu()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\n[!] Program kapatıldı!" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"\n[!] HATA: {e}" + Style.RESET_ALL)
        print(Fore.YELLOW + "[!] Kütüphaneleri yükle: pip install requests colorama beautifulsoup4 dnspython python-whois" + Style.RESET_ALL)
