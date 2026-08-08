#!/usr/bin/env python3
# ============================================================
# MORITZ IP LOCATOR PRO v1.0
# GERÇEK KONUM BULMA ARACI
# SAHİBE: MORİTZ
# ============================================================

import requests
import json
import sys
import time
import os
import socket
import re
from colorama import Fore, Style, init
from urllib.parse import urlparse
import subprocess

init(autoreset=True)

class MoritzIPLocator:
    def __init__(self):
        self.session = requests.Session()
        self.results = {}
        
        # Chrome User-Agent
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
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

    def banner(self):
        os.system('clear')
        print(Fore.RED + """
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║     ██╗██████╗     ██╗      ██████╗  ██████╗ █████╗ ████████╗   ║
║     ██║╚════██╗    ██║     ██╔═══██╗██╔════╝██╔══██╗╚══██╔══╝   ║
║     ██║ █████╔╝    ██║     ██║   ██║██║     ███████║   ██║      ║
║     ██║██╔═══╝     ██║     ██║   ██║██║     ██╔══██║   ██║      ║
║     ██║███████╗    ███████╗╚██████╔╝╚██████╗██║  ██║   ██║      ║
║     ╚═╝╚══════╝    ╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝   ╚═╝      ║
║                                                                    ║
║              M O R I T Z  I P  L O C A T O R                    ║
║                    SAHİBE: MORİTZ                                ║
║              GERÇEK KONUM BULMA ARACI                           ║
╚════════════════════════════════════════════════════════════════════╝
        """ + Style.RESET_ALL)

    def get_location(self, ip=None):
        """IP konum bilgilerini al"""
        
        if not ip:
            ip = self.get_my_ip()
        
        print(Fore.CYAN + "\n🔍 IP ADRESİ: " + Fore.YELLOW + ip + Style.RESET_ALL)
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)
        
        # 1. ip-api.com (hızlı ve güvenilir)
        self.get_ip_api(ip)
        
        # 2. ipinfo.io (detaylı)
        self.get_ipinfo(ip)
        
        # 3. ip-api.com/json (alternatif)
        self.get_ip_api_json(ip)
        
        # 4. Google DNS ile kontrol
        self.check_dns(ip)
        
        # 5. Whois bilgileri
        self.get_whois(ip)
        
        # 6. ISP bilgileri
        self.get_isp(ip)
        
        # Sonuçları göster
        self.show_results(ip)

    def get_my_ip(self):
        """Kendi IP'ni bul"""
        try:
            response = requests.get('https://api.ipify.org', timeout=5)
            return response.text.strip()
        except:
            try:
                response = requests.get('http://ip-api.com/line/', timeout=5)
                return response.text.strip()
            except:
                return "Bilinmiyor"

    def get_ip_api(self, ip):
        """ip-api.com API ile"""
        try:
            url = f"http://ip-api.com/json/{ip}"
            response = requests.get(url, headers=self.headers, timeout=5)
            data = response.json()
            
            if data.get('status') == 'success':
                self.results['ip-api'] = {
                    'ip': data.get('query'),
                    'country': data.get('country'),
                    'countryCode': data.get('countryCode'),
                    'region': data.get('regionName'),
                    'city': data.get('city'),
                    'zip': data.get('zip'),
                    'lat': data.get('lat'),
                    'lon': data.get('lon'),
                    'timezone': data.get('timezone'),
                    'isp': data.get('isp'),
                    'org': data.get('org'),
                    'as': data.get('as'),
                }
        except:
            pass

    def get_ipinfo(self, ip):
        """ipinfo.io API ile"""
        try:
            url = f"https://ipinfo.io/{ip}/json"
            response = requests.get(url, headers=self.headers, timeout=5)
            data = response.json()
            
            if 'ip' in data:
                self.results['ipinfo'] = {
                    'ip': data.get('ip'),
                    'hostname': data.get('hostname'),
                    'city': data.get('city'),
                    'region': data.get('region'),
                    'country': data.get('country'),
                    'loc': data.get('loc'),
                    'org': data.get('org'),
                    'postal': data.get('postal'),
                    'timezone': data.get('timezone'),
                }
        except:
            pass

    def get_ip_api_json(self, ip):
        """Alternatif API"""
        try:
            url = f"https://ipapi.co/{ip}/json/"
            response = requests.get(url, headers=self.headers, timeout=5)
            data = response.json()
            
            if 'ip' in data:
                self.results['ipapi'] = {
                    'ip': data.get('ip'),
                    'country': data.get('country_name'),
                    'countryCode': data.get('country_code'),
                    'region': data.get('region'),
                    'city': data.get('city'),
                    'lat': data.get('latitude'),
                    'lon': data.get('longitude'),
                    'isp': data.get('org'),
                    'postal': data.get('postal'),
                    'timezone': data.get('timezone'),
                }
        except:
            pass

    def check_dns(self, ip):
        """DNS kontrolü"""
        try:
            hostname = socket.gethostbyaddr(ip)
            self.results['dns'] = {
                'hostname': hostname[0],
                'aliases': hostname[1],
            }
        except:
            pass

    def get_whois(self, ip):
        """WHOIS bilgileri"""
        try:
            import subprocess
            result = subprocess.run(['whois', ip], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                self.results['whois'] = result.stdout[:500]
        except:
            pass

    def get_isp(self, ip):
        """ISP bilgileri"""
        try:
            url = f"https://ipinfo.io/{ip}"
            response = requests.get(url, headers=self.headers, timeout=5)
            html = response.text
            
            # ISP ve organizasyon bilgilerini çıkar
            org_match = re.search(r'<td><strong>Org</strong></td>\s*<td>(.*?)</td>', html, re.DOTALL)
            isp_match = re.search(r'<td><strong>ISP</strong></td>\s*<td>(.*?)</td>', html, re.DOTALL)
            
            if org_match or isp_match:
                self.results['isp_details'] = {
                    'org': org_match.group(1).strip() if org_match else None,
                    'isp': isp_match.group(1).strip() if isp_match else None,
                }
        except:
            pass

    def show_results(self, ip):
        """Sonuçları göster"""
        
        print(Fore.CYAN + "\n" + "=" * 70 + Style.RESET_ALL)
        print(Fore.RED + "📊 IP BİLGİLERİ" + Style.RESET_ALL)
        print(Fore.CYAN + "=" * 70 + Style.RESET_ALL)
        
        # En kapsamlı kaynağı seç
        best = self.results.get('ip-api') or self.results.get('ipinfo') or self.results.get('ipapi')
        
        if best:
            print(Fore.YELLOW + "\n📍 KONUM BİLGİLERİ:" + Style.RESET_ALL)
            print(Fore.GREEN + f"   IP Adresi: {best.get('ip', ip)}")
            print(Fore.GREEN + f"   Ülke: {best.get('country', 'Bilinmiyor')}")
            print(Fore.GREEN + f"   Ülke Kodu: {best.get('countryCode', 'Bilinmiyor')}")
            print(Fore.GREEN + f"   Şehir: {best.get('city', 'Bilinmiyor')}")
            print(Fore.GREEN + f"   Bölge: {best.get('region', 'Bilinmiyor')}")
            print(Fore.GREEN + f"   Posta Kodu: {best.get('zip', best.get('postal', 'Bilinmiyor'))}")
            
            # Koordinatlar
            lat = best.get('lat') or best.get('latitude')
            lon = best.get('lon') or best.get('longitude')
            if lat and lon:
                print(Fore.GREEN + f"   Enlem: {lat}")
                print(Fore.GREEN + f"   Boylam: {lon}")
                print(Fore.CYAN + f"   Google Maps: https://www.google.com/maps?q={lat},{lon}" + Style.RESET_ALL)
            
            print(Fore.GREEN + f"   Zaman Dilimi: {best.get('timezone', 'Bilinmiyor')}")
        
        # ISP bilgileri
        isp_data = self.results.get('isp_details', {})
        if isp_data or best.get('isp') or best.get('org'):
            print(Fore.YELLOW + "\n🌐 ISP VE ORGANİZASYON:" + Style.RESET_ALL)
            print(Fore.GREEN + f"   ISP: {isp_data.get('isp') or best.get('isp') or best.get('org') or 'Bilinmiyor'}")
            print(Fore.GREEN + f"   Organizasyon: {isp_data.get('org') or best.get('org') or 'Bilinmiyor'}")
            if best.get('as'):
                print(Fore.GREEN + f"   AS: {best.get('as')}")
        
        # Hostname
        dns_data = self.results.get('dns', {})
        if dns_data and dns_data.get('hostname'):
            print(Fore.YELLOW + "\n🖥️ DNS BİLGİLERİ:" + Style.RESET_ALL)
            print(Fore.GREEN + f"   Hostname: {dns_data.get('hostname')}")
            if dns_data.get('aliases'):
                print(Fore.GREEN + f"   Aliases: {', '.join(dns_data['aliases'])}")
        
        # API kaynakları
        print(Fore.YELLOW + "\n📡 API KAYNAKLARI:" + Style.RESET_ALL)
        apis = ['ip-api', 'ipinfo', 'ipapi']
        for api in apis:
            if api in self.results:
                print(Fore.GREEN + f"   ✓ {api}.com")
        
        # Rapor kaydet
        self.save_report(ip)

    def save_report(self, ip):
        """Rapor kaydet"""
        filename = f"moritz_ip_{ip}_{int(time.time())}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("MORITZ IP LOCATOR PRO RAPORU\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"IP: {ip}\n")
            f.write(f"Tarih: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Tüm verileri yaz
            for source, data in self.results.items():
                if isinstance(data, dict):
                    f.write(f"\n{source.upper()}:\n")
                    f.write("-" * 40 + "\n")
                    for key, value in data.items():
                        if value:
                            f.write(f"  {key}: {value}\n")
                elif isinstance(data, str):
                    f.write(f"\n{source.upper()}:\n")
                    f.write("-" * 40 + "\n")
                    f.write(f"{data}\n")
        
        print(Fore.CYAN + "\n" + "=" * 70 + Style.RESET_ALL)
        print(Fore.GREEN + f"[+] RAPOR KAYDEDİLDİ: {filename}" + Style.RESET_ALL)

    def menu(self):
        while True:
            self.banner()
            print("""
╔════════════════════════════════════════════════════════════════════╗
║                    IP LOCATOR MODÜLLERİ                          ║
╠════════════════════════════════════════════════════════════════════╣
║  1. 🔍 KENDİ IP KONUMUMU BUL                                     ║
║  2. 🔍 IP ADRESİ GİR (Özel IP)                                  ║
║  3. 🔍 DOMAİN GİR (site.com)                                    ║
║  4. 📊 SON RAPORU GÖR                                           ║
║  5. 🚪 ÇIKIŞ                                                    ║
╚════════════════════════════════════════════════════════════════════╝
            """)
            
            choice = input(Fore.GREEN + "🎯 Seçiminiz (1-5): " + Style.RESET_ALL)
            
            if choice == '1':
                print(Fore.YELLOW + "\n[+] Kendi IP adresiniz bulunuyor..." + Style.RESET_ALL)
                ip = self.get_my_ip()
                self.get_location(ip)
                
            elif choice == '2':
                ip = input(Fore.CYAN + "🌐 IP Adresi: " + Style.RESET_ALL).strip()
                if ip:
                    self.get_location(ip)
                else:
                    print(Fore.RED + "❌ IP girilmedi!" + Style.RESET_ALL)
                    
            elif choice == '3':
                domain = input(Fore.CYAN + "🌐 Domain: " + Style.RESET_ALL).strip()
                try:
                    ip = socket.gethostbyname(domain)
                    print(Fore.GREEN + f"\n[+] {domain} -> {ip}" + Style.RESET_ALL)
                    self.get_location(ip)
                except:
                    print(Fore.RED + "❌ Domain çözülemedi!" + Style.RESET_ALL)
                    
            elif choice == '4':
                import glob
                files = glob.glob('moritz_ip_*.txt')
                if files:
                    latest = sorted(files)[-1]
                    print(Fore.CYAN + f"\n📄 Rapor: {latest}" + Style.RESET_ALL)
                    with open(latest, 'r') as f:
                        print(Fore.YELLOW + f.read() + Style.RESET_ALL)
                else:
                    print(Fore.RED + "❌ Rapor bulunamadı!" + Style.RESET_ALL)
                    
            elif choice == '5':
                print(Fore.RED + "\n👋 MORITZ IP LOCATOR kapatılıyor..." + Style.RESET_ALL)
                break
                
            else:
                print(Fore.RED + "❌ Geçersiz seçim!" + Style.RESET_ALL)
            
            input(Fore.CYAN + "\nDevam etmek için ENTER..." + Style.RESET_ALL)

if __name__ == "__main__":
    try:
        tool = MoritzIPLocator()
        tool.menu()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\n[!] Program kapatıldı!" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"\n[!] HATA: {e}" + Style.RESET_ALL)
        print(Fore.YELLOW + "[!] 'pip install requests colorama' yapmayı dene" + Style.RESET_ALL)
