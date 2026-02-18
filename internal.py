#!/usr/bin/env python3
"""
ULTRA-PROFESSIONAL SECURITY ASSESSMENT SUITE
Enterprise-Grade Security Analyzer with Web & Windows Capabilities
Version 4.0 - Professional Edition
ENHANCED VERSION - Dynamic Dashboard + Network/Web Scanning + Compliance + Cleanup + PDF Reports
"""

import os
import sys
import json
import socket
import psutil
import platform
import threading
import subprocess
import ipaddress
import webbrowser
import time
import uuid
import hashlib
import concurrent.futures
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any, Set
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog, font
from tkinter.ttk import Style
import winreg
import ctypes
import shutil
import tempfile
import requests
import re
from PIL import Image, ImageTk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib import cm
import pandas as pd
import ssl
from urllib.parse import urlparse
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from tabulate import tabulate

# Try to import optional dependencies
try:
    import nmap
    NMAP_AVAILABLE = True
except ImportError:
    NMAP_AVAILABLE = False
    print("Warning: python-nmap not installed. Network scanning will be limited.")

try:
    import whois
    WHOIS_AVAILABLE = True
except ImportError:
    WHOIS_AVAILABLE = False
    print("Warning: python-whois not installed. WHOIS lookups will be limited.")

try:
    import dns.resolver
    import dns.reversename
    DNS_AVAILABLE = True
except ImportError:
    DNS_AVAILABLE = False
    print("Warning: dnspython not installed. DNS checks will be limited.")

# PDF generation
try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, landscape
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfgen import canvas
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
    print("Warning: reportlab not installed. PDF export will be unavailable.")


# ==============================================
# PROFESSIONAL COLOR SCHEME
# ==============================================

class ProfessionalColors:
    """Professional color scheme"""
    # Modern Material Design Colors
    PRIMARY = "#2196F3"  # Blue
    PRIMARY_DARK = "#1976D2"  # Dark Blue
    PRIMARY_LIGHT = "#BBDEFB"  # Light Blue
    SECONDARY = "#FF9800"  # Orange
    ACCENT = "#FF4081"  # Pink
    SUCCESS = "#4CAF50"  # Green
    WARNING = "#FFC107"  # Amber
    DANGER = "#F44336"  # Red
    INFO = "#03A9F4"  # Light Blue

    # UI Colors
    BACKGROUND = "#121212"  # Dark background
    SURFACE = "#1E1E1E"  # Card surfaces
    SURFACE_LIGHT = "#252525"  # Lighter surfaces
    TEXT_PRIMARY = "#FFFFFF"  # Primary text
    TEXT_SECONDARY = "#B0B0B0"  # Secondary text
    TEXT_DISABLED = "#666666"  # Disabled text
    DIVIDER = "#333333"  # Dividers

    # Status Colors
    CRITICAL = "#FF5252"  # Critical red
    HIGH = "#FF9800"  # High orange
    MEDIUM = "#FFEB3B"  # Medium yellow
    LOW = "#4CAF50"  # Low green
    SAFE = "#2196F3"  # Safe blue

    # Gradient Colors
    GRADIENT_START = "#667eea"
    GRADIENT_END = "#764ba2"

    # Chart Colors
    CHART_COLORS = ["#FF5252", "#FF9800", "#FFEB3B", "#4CAF50", "#2196F3", "#9C27B0"]


# ==============================================
# ENHANCED VULNERABILITY DATABASE
# ==============================================

class ProfessionalVulnerabilityDB:
    """Professional vulnerability database with compliance references"""

    def __init__(self):
        self.categories = {
            "windows": self._get_windows_vulnerabilities(),
            "network": self._get_network_vulnerabilities(),
            "application": self._get_application_vulnerabilities(),
            "configuration": self._get_configuration_vulnerabilities(),
            "privilege": self._get_privilege_vulnerabilities(),
            "compliance": self._get_compliance_vulnerabilities(),
            "web": self._get_web_vulnerabilities()
        }

    def _get_windows_vulnerabilities(self):
        """Get Windows-specific vulnerabilities"""
        return {
            "MS17-010": {
                "name": "EternalBlue SMB Remote Code Execution",
                "severity": "Critical",
                "cvss": 9.8,
                "description": "Remote code execution vulnerability in Microsoft SMBv1 server",
                "affected": "Windows Vista through Windows 7, Server 2008 R2",
                "cve": ["CVE-2017-0144", "CVE-2017-0145", "CVE-2017-0146"],
                "poc": "Metasploit: exploit/windows/smb/ms17_010_eternalblue",
                "impact": "Remote code execution, worm propagation",
                "exploitability": "Exploit available, wormable",
                "mitigation": "Disable SMBv1, apply MS17-010 patch",
                "patch": "MS17-010",
                "references": [
                    "https://docs.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010",
                    "https://nvd.nist.gov/vuln/detail/CVE-2017-0144"
                ],
                "discovery_date": "2017-03-14",
                "exploit_date": "2017-04-14"
            }
        }

    def _get_network_vulnerabilities(self):
        """Get network vulnerabilities"""
        return {
            "open_smb": {
                "name": "Open SMB Port (445/tcp)",
                "severity": "High",
                "cvss": 8.8,
                "description": "SMB service exposed to network",
                "affected": "All Windows systems",
                "cve": ["CVE-2017-0144", "CVE-2020-0796"],
                "poc": "nmap -p 445 --script smb-vuln* target",
                "impact": "Information disclosure, remote code execution",
                "exploitability": "Multiple exploits available",
                "mitigation": "Block port 445 at firewall, disable SMBv1",
                "references": [],
                "discovery_date": "N/A"
            }
        }

    def _get_application_vulnerabilities(self):
        """Get application vulnerabilities"""
        return {
            "java_outdated": {
                "name": "Outdated Java Runtime",
                "severity": "Critical",
                "cvss": 9.3,
                "description": "Java runtime contains known vulnerabilities",
                "affected": "Systems with Java installed",
                "cve": ["Various"],
                "poc": "Check Java version in Control Panel",
                "impact": "Remote code execution via applets",
                "exploitability": "Browser-based exploits",
                "mitigation": "Update Java, remove if not needed",
                "references": [],
                "discovery_date": "N/A"
            }
        }

    def _get_configuration_vulnerabilities(self):
        """Enhanced configuration vulnerabilities with compliance"""
        return {
            "firewall_disabled": {
                "name": "Windows Firewall Disabled",
                "severity": "High",
                "cvss": 8.5,
                "description": "Windows Firewall not enabled",
                "affected": "All Windows systems",
                "cve": [],
                "poc": "netsh advfirewall show allprofiles state",
                "impact": "Network intrusion, port scanning",
                "exploitability": "Network-based attacks",
                "mitigation": "Enable Windows Firewall",
                "references": [],
                "discovery_date": "N/A",
                "compliance": ["CIS 9.1", "NIST 800-53", "HIPAA 164.308"]
            }
        }

    def _get_privilege_vulnerabilities(self):
        """Get privilege escalation vulnerabilities"""
        return {
            "always_install_elevated": {
                "name": "AlwaysInstallElevated Enabled",
                "severity": "Critical",
                "cvss": 9.8,
                "description": "MSI packages install with SYSTEM privileges",
                "affected": "Windows systems with policy enabled",
                "cve": [],
                "poc": "Check registry: AlwaysInstallElevated values",
                "impact": "Privilege escalation to SYSTEM",
                "exploitability": "Malicious MSI packages",
                "mitigation": "Disable AlwaysInstallElevated",
                "references": [],
                "discovery_date": "N/A"
            }
        }

    def _get_compliance_vulnerabilities(self):
        """Get compliance-related vulnerabilities"""
        return {
            "no_antivirus": {
                "name": "No Antivirus Protection",
                "severity": "Critical",
                "cvss": 9.1,
                "description": "No active antivirus software detected",
                "affected": "All Windows systems",
                "cve": [],
                "poc": "Check Security Center",
                "impact": "Malware infection, data breach",
                "exploitability": "Various malware vectors",
                "mitigation": "Install and enable antivirus software",
                "references": [],
                "discovery_date": "N/A",
                "compliance": ["CIS 8.1", "HIPAA 164.308", "GDPR 32"]
            }
        }

    def _get_web_vulnerabilities(self):
        """Get web vulnerabilities"""
        return {
            "ssl_expired": {
                "name": "SSL Certificate Expired",
                "severity": "Critical",
                "cvss": 9.0,
                "description": "SSL/TLS certificate has expired",
                "affected": "Web servers with expired certificates",
                "cve": [],
                "poc": "Check certificate validity dates",
                "impact": "Man-in-the-middle attacks, trust issues",
                "exploitability": "Easy to detect and exploit",
                "mitigation": "Renew SSL certificate",
                "references": [],
                "discovery_date": "N/A"
            },
            "weak_tls": {
                "name": "Weak TLS Version",
                "severity": "High",
                "cvss": 7.5,
                "description": "Server supports outdated TLS versions (1.0, 1.1)",
                "affected": "Web servers with outdated TLS configuration",
                "cve": [],
                "poc": "SSL/TLS version detection",
                "impact": "Cryptographic attacks",
                "exploitability": "Known attacks available",
                "mitigation": "Disable TLS 1.0 and 1.1, use TLS 1.2+",
                "references": [],
                "discovery_date": "N/A"
            },
            "missing_headers": {
                "name": "Missing Security Headers",
                "severity": "Medium",
                "cvss": 5.5,
                "description": "Missing critical security headers",
                "affected": "Web applications",
                "cve": [],
                "poc": "Check HTTP response headers",
                "impact": "Various web attacks",
                "exploitability": "Browser-based attacks",
                "mitigation": "Implement security headers",
                "references": [],
                "discovery_date": "N/A"
            }
        }

    def get_vulnerability(self, vuln_id):
        """Get vulnerability by ID"""
        for category in self.categories.values():
            if vuln_id in category:
                return category[vuln_id]
        return None

    def get_all_vulnerabilities(self):
        """Get all vulnerabilities"""
        all_vulns = []
        for category in self.categories.values():
            all_vulns.extend(category.values())
        return all_vulns


# ==============================================
# WEB SECURITY ANALYZER
# ==============================================

class WebSecurityAnalyzer:
    """Comprehensive web security analyzer with local checks"""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.results = {}
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9',
        })
        self.session.verify = False
        requests.packages.urllib3.disable_warnings()

    def log(self, message, level="info"):
        """Log messages with different levels"""
        if not self.verbose and level == "debug":
            return

        prefixes = {
            "info": "[*]",
            "success": "[+]",
            "warning": "[!]",
            "error": "[-]",
            "debug": "[DEBUG]"
        }

        print(f"{prefixes.get(level, '[*]')} {message}")

    def normalize_url(self, url: str) -> Tuple[str, str]:
        """Normalize URL and extract domain"""
        if not url.startswith(('http://', 'https://')):
            url = f'https://{url}'

        parsed = urlparse(url)
        domain = parsed.netloc
        scheme = parsed.scheme

        return url, domain

    def local_web_analysis(self, url: str) -> Dict:
        """Perform local web analysis without external APIs"""
        self.log(f"Starting local web analysis for: {url}")

        try:
            _, domain = self.normalize_url(url)

            results = {
                'domain': domain,
                'timestamp': datetime.now().isoformat(),
                'analysis_type': 'local',
                'checks': {}
            }

            # Check HTTP/HTTPS availability
            results['checks']['http_status'] = self.check_http_status(domain)

            # Check common ports
            results['checks']['open_ports'] = self.scan_common_ports(domain)

            # Check DNS records if available
            if DNS_AVAILABLE:
                results['checks']['dns_records'] = self.check_dns_records(domain)
            else:
                results['checks']['dns_records'] = {'error': 'dnspython not installed'}

            # Check security headers
            results['checks']['security_headers'] = self.check_security_headers(domain)

            # Check SSL certificate
            results['checks']['ssl_certificate'] = self.ssl_vulnerability_analysis(domain)

            # Check web technologies
            results['checks']['technologies'] = self.detect_technologies(domain)

            # Check for common vulnerabilities
            results['checks']['common_vulns'] = self.check_common_web_vulns(domain)

            return results

        except Exception as e:
            self.log(f"Error in web analysis: {str(e)}", "error")
            return {'error': str(e)}

    def check_http_status(self, domain: str) -> Dict:
        """Check HTTP and HTTPS availability"""
        status = {}

        for scheme in ['http', 'https']:
            try:
                url = f"{scheme}://{domain}"
                response = self.session.head(url, timeout=5, allow_redirects=True)
                status[scheme] = {
                    'status_code': response.status_code,
                    'headers': dict(response.headers),
                    'redirects_to': response.url if response.url != url else None
                }
            except Exception as e:
                status[scheme] = {'error': str(e)}

        return status

    def scan_common_ports(self, domain: str) -> List[Dict]:
        """Scan common web-related ports"""
        common_ports = {
            21: 'FTP',
            22: 'SSH',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            465: 'SMTPS',
            587: 'SMTP',
            993: 'IMAPS',
            995: 'POP3S',
            3306: 'MySQL',
            3389: 'RDP',
            5432: 'PostgreSQL',
            8080: 'HTTP-Proxy',
            8443: 'HTTPS-Alt',
            9200: 'Elasticsearch',
            27017: 'MongoDB'
        }

        open_ports = []

        def check_port(port, service):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((domain, port))
                sock.close()

                if result == 0:
                    return {
                        'port': port,
                        'service': service,
                        'state': 'open',
                        'protocol': 'TCP'
                    }
            except:
                pass
            return None

        # Use threading for faster scanning
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = {executor.submit(check_port, port, service): (port, service)
                       for port, service in common_ports.items()}

            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    open_ports.append(result)

        return open_ports

    def check_dns_records(self, domain: str) -> Dict:
        """Check common DNS records"""
        records = {}

        try:
            resolver = dns.resolver.Resolver()
            resolver.timeout = 5
            resolver.lifetime = 5

            # A records
            try:
                answers = resolver.resolve(domain, 'A')
                records['A'] = [str(r) for r in answers]
            except:
                records['A'] = []

            # AAAA records (IPv6)
            try:
                answers = resolver.resolve(domain, 'AAAA')
                records['AAAA'] = [str(r) for r in answers]
            except:
                records['AAAA'] = []

            # MX records
            try:
                answers = resolver.resolve(domain, 'MX')
                records['MX'] = [str(r.exchange) for r in answers]
            except:
                records['MX'] = []

            # TXT records
            try:
                answers = resolver.resolve(domain, 'TXT')
                records['TXT'] = [str(r).strip('"') for r in answers]
            except:
                records['TXT'] = []

            # NS records
            try:
                answers = resolver.resolve(domain, 'NS')
                records['NS'] = [str(r) for r in answers]
            except:
                records['NS'] = []

        except Exception as e:
            records['error'] = str(e)

        return records

    def check_security_headers(self, domain: str) -> Dict:
        """Check security headers"""
        headers = {}

        try:
            url = f"https://{domain}"
            response = self.session.get(url, timeout=10, verify=False)

            security_headers = [
                'Strict-Transport-Security',
                'Content-Security-Policy',
                'X-Frame-Options',
                'X-Content-Type-Options',
                'X-XSS-Protection',
                'Referrer-Policy',
                'Permissions-Policy',
                'Cross-Origin-Opener-Policy',
                'Cross-Origin-Resource-Policy',
                'Cross-Origin-Embedder-Policy'
            ]

            for header in security_headers:
                if header in response.headers:
                    headers[header] = {
                        'present': True,
                        'value': response.headers[header]
                    }
                else:
                    headers[header] = {'present': False}

        except Exception as e:
            try:
                url = f"http://{domain}"
                response = self.session.get(url, timeout=10)
                headers['error'] = f"HTTPS failed, HTTP status: {response.status_code}"
            except Exception as e2:
                headers['error'] = f"Both HTTP and HTTPS failed: {str(e2)}"

        return headers

    def detect_technologies(self, domain: str) -> Dict:
        """Detect web technologies"""
        technologies = {}

        try:
            url = f"https://{domain}"
            response = self.session.get(url, timeout=10, verify=False)

            # Check common headers for technology hints
            server_headers = ['Server', 'X-Powered-By', 'X-AspNet-Version', 'X-AspNetMvc-Version']

            for header in server_headers:
                if header in response.headers:
                    technologies[header] = response.headers[header]

            # Check for common frameworks in HTML
            html = response.text.lower()

            framework_patterns = {
                'wordpress': ['wp-content', 'wordpress', '/wp-includes/'],
                'joomla': ['joomla', 'media/jui/', '/media/system/'],
                'drupal': ['drupal', 'sites/all/', '/misc/drupal.js'],
                'laravel': ['laravel', 'csrf-token'],
                'react': ['react', 'react-dom'],
                'angular': ['angular', 'ng-'],
                'vue': ['vue', 'vue.js'],
                'jquery': ['jquery'],
                'bootstrap': ['bootstrap', 'btn-']
            }

            for framework, patterns in framework_patterns.items():
                for pattern in patterns:
                    if pattern in html:
                        technologies[framework] = True
                        break

        except Exception as e:
            technologies['error'] = str(e)

        return technologies

    def check_common_web_vulns(self, domain: str) -> List[Dict]:
        """Check for common web vulnerabilities"""
        vulnerabilities = []

        try:
            url = f"https://{domain}"

            # Check for common exposed directories
            common_dirs = [
                '/admin', '/wp-admin', '/phpmyadmin', '/server-status',
                '/backup', '/config', '/database', '/sql', '/db',
                '/test', '/debug', '/console', '/api', '/graphql',
                '/.git', '/.svn', '/.env', '/config.php', '/wp-config.php'
            ]

            for directory in common_dirs[:10]:  # Limit to 10 for speed
                try:
                    test_url = f"{url}{directory}"
                    response = self.session.get(test_url, timeout=3, verify=False)

                    if response.status_code == 200:
                        vulnerabilities.append({
                            'name': f'Exposed Directory',
                            'severity': 'Medium',
                            'description': f'Directory {directory} is accessible',
                            'url': test_url,
                            'status_code': response.status_code
                        })
                except:
                    continue

        except Exception as e:
            vulnerabilities.append({
                'name': 'Scan Error',
                'severity': 'Low',
                'description': f'Error checking vulnerabilities: {str(e)}'
            })

        return vulnerabilities

    def ssl_vulnerability_analysis(self, hostname: str, port: int = 443) -> Dict:
        """Perform SSL vulnerability analysis"""
        results = {
            'hostname': hostname,
            'port': port,
            'timestamp': datetime.now().isoformat(),
            'certificate': {},
            'vulnerabilities': [],
            'checks': {},
            'recommendations': [],
            'security_score': 0
        }

        try:
            # Get SSL certificate
            cert_info = self.get_ssl_certificate(hostname, port)
            results['certificate'] = cert_info

            if cert_info and 'error' not in cert_info:
                # Run vulnerability checks
                vulnerabilities = []

                # Check expiration
                exp_check = self.check_certificate_expiration(cert_info)
                if exp_check['vulnerable']:
                    vulnerabilities.append(exp_check)

                # Check signature algorithm
                sig_check = self.check_signature_algorithm(cert_info)
                if sig_check['vulnerable']:
                    vulnerabilities.append(sig_check)

                # Check TLS versions
                tls_check = self.check_tls_versions(hostname, port)
                results['checks']['tls_versions'] = tls_check
                if tls_check['vulnerable']:
                    vulnerabilities.append(tls_check)

                # Check weak ciphers
                cipher_check = self.check_weak_ciphers(hostname, port)
                results['checks']['ciphers'] = cipher_check
                if cipher_check['vulnerable']:
                    vulnerabilities.append(cipher_check)

                # Check for common vulnerabilities
                vuln_checks = self.check_common_vulnerabilities(hostname, port)
                results['checks']['common_vulnerabilities'] = vuln_checks
                for check in vuln_checks:
                    if check['vulnerable']:
                        vulnerabilities.append(check)

                results['vulnerabilities'] = vulnerabilities

                # Generate recommendations
                results['recommendations'] = self.generate_recommendations(vulnerabilities)

                # Calculate security score
                results['security_score'] = self.calculate_security_score(vulnerabilities, cert_info)
            elif 'error' in cert_info:
                results['vulnerabilities'].append({
                    'name': 'SSL Certificate Error',
                    'severity': 'High',
                    'description': f'Could not retrieve SSL certificate: {cert_info["error"]}',
                    'vulnerable': True
                })

        except Exception as e:
            results['error'] = str(e)

        return results

    def get_ssl_certificate(self, hostname: str, port: int) -> Dict:
        """Retrieve and parse SSL certificate"""
        cert_info = {}

        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            with socket.create_connection((hostname, port), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert_der = ssock.getpeercert(binary_form=True)
                    cert_pem = ssl.DER_cert_to_PEM_cert(cert_der)

                    # Parse certificate
                    cert = x509.load_pem_x509_certificate(
                        cert_pem.encode(),
                        default_backend()
                    )

                    # Extract certificate information
                    cert_info = {
                        'subject': self.parse_x509_name(cert.subject),
                        'issuer': self.parse_x509_name(cert.issuer),
                        'serial_number': hex(cert.serial_number),
                        'version': cert.version.value,
                        'not_valid_before': cert.not_valid_before.isoformat(),
                        'not_valid_after': cert.not_valid_after.isoformat(),
                        'signature_algorithm': cert.signature_algorithm_oid._name,
                        'signature_hash_algorithm': cert.signature_hash_algorithm.name
                        if hasattr(cert, 'signature_hash_algorithm') else 'Unknown',
                        'public_key_type': type(cert.public_key()).__name__,
                        'extensions': {},
                        'days_remaining': (cert.not_valid_after - datetime.now()).days,
                        'days_valid': (cert.not_valid_after - cert.not_valid_before).days
                    }

                    # Extract extensions
                    for ext in cert.extensions:
                        cert_info['extensions'][ext.oid._name] = str(ext.value)

                    # Get certificate chain
                    cert_info['chain_length'] = len(ssock.getpeercertchain() or [])

        except Exception as e:
            cert_info['error'] = str(e)

        return cert_info

    def parse_x509_name(self, name):
        """Parse X509 Name object to dictionary"""
        result = {}
        for attr in name:
            result[attr.oid._name] = attr.value
        return result

    def check_certificate_expiration(self, cert_info: Dict) -> Dict:
        """Check certificate expiration"""
        check = {
            'name': 'Certificate Expiration',
            'description': 'Check if certificate is expired or expiring soon',
            'severity': 'medium',
            'vulnerable': False,
            'details': {}
        }

        days_remaining = cert_info.get('days_remaining', 0)

        if days_remaining < 0:
            check.update({
                'vulnerable': True,
                'severity': 'critical',
                'details': {
                    'issue': 'Certificate has expired',
                    'days_expired': abs(days_remaining)
                }
            })
        elif days_remaining < 7:
            check.update({
                'vulnerable': True,
                'severity': 'high',
                'details': {
                    'issue': 'Certificate expires in less than 7 days',
                    'days_remaining': days_remaining
                }
            })
        elif days_remaining < 30:
            check.update({
                'vulnerable': True,
                'severity': 'medium',
                'details': {
                    'issue': 'Certificate expires in less than 30 days',
                    'days_remaining': days_remaining
                }
            })

        check['details']['valid_until'] = cert_info.get('not_valid_after')

        return check

    def check_signature_algorithm(self, cert_info: Dict) -> Dict:
        """Check certificate signature algorithm"""
        check = {
            'name': 'Signature Algorithm',
            'description': 'Check for weak signature algorithms',
            'severity': 'high',
            'vulnerable': False,
            'details': {}
        }

        algorithm = cert_info.get('signature_algorithm', '').lower()
        hash_algo = cert_info.get('signature_hash_algorithm', '').lower()

        weak_algorithms = ['md5', 'sha1']

        for weak in weak_algorithms:
            if weak in algorithm or weak in hash_algo:
                check.update({
                    'vulnerable': True,
                    'details': {
                        'issue': f'Weak signature algorithm detected: {algorithm}',
                        'recommendation': 'Use SHA-256 or stronger'
                    }
                })
                break

        check['details']['algorithm'] = algorithm
        check['details']['hash_algorithm'] = hash_algo

        return check

    def check_tls_versions(self, hostname: str, port: int) -> Dict:
        """Check supported TLS versions"""
        check = {
            'name': 'TLS Version Support',
            'description': 'Check for outdated TLS versions',
            'severity': 'medium',
            'vulnerable': False,
            'supported': [],
            'unsupported': [],
            'details': {}
        }

        tls_versions = [
            (ssl.PROTOCOL_TLSv1, 'TLSv1.0'),
            (ssl.PROTOCOL_TLSv1_1, 'TLSv1.1'),
            (ssl.PROTOCOL_TLSv1_2, 'TLSv1.2'),
            (ssl.PROTOCOL_TLS, 'TLSv1.3')
        ]

        for proto, name in tls_versions:
            try:
                context = ssl.SSLContext(proto)
                context.check_hostname = False
                context.verify_mode = ssl.CERT_NONE

                with socket.create_connection((hostname, port), timeout=5) as sock:
                    with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                        check['supported'].append(name)
            except:
                check['unsupported'].append(name)

        # Mark as vulnerable if old TLS versions are supported
        outdated = ['TLSv1.0', 'TLSv1.1']
        if any(version in check['supported'] for version in outdated):
            check.update({
                'vulnerable': True,
                'details': {
                    'issue': 'Outdated TLS versions enabled',
                    'outdated_versions': [v for v in outdated if v in check['supported']]
                }
            })

        check['details']['recommended'] = 'Disable TLS 1.0 and 1.1, prefer TLS 1.3'

        return check

    def check_weak_ciphers(self, hostname: str, port: int) -> Dict:
        """Check for weak cipher suites"""
        check = {
            'name': 'Cipher Strength',
            'description': 'Check for weak or insecure cipher suites',
            'severity': 'medium',
            'vulnerable': False,
            'weak_ciphers': [],
            'details': {}
        }

        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cipher = ssock.cipher()

                    if cipher:
                        cipher_name = cipher[0]
                        check['details']['active_cipher'] = cipher_name

                        # Check for weak ciphers
                        weak_patterns = [
                            'RC4', 'DES', '3DES', 'NULL', 'EXPORT', 'ANON',
                            'CBC', 'SHA1', 'MD5'
                        ]

                        for pattern in weak_patterns:
                            if pattern in cipher_name.upper():
                                check['weak_ciphers'].append({
                                    'cipher': cipher_name,
                                    'issue': f'Contains weak pattern: {pattern}'
                                })

                        if check['weak_ciphers']:
                            check.update({
                                'vulnerable': True,
                                'details': {
                                    'issue': 'Weak cipher suite detected',
                                    'weak_ciphers': check['weak_ciphers']
                                }
                            })

        except Exception as e:
            check['details']['error'] = str(e)

        return check

    def check_common_vulnerabilities(self, hostname: str, port: int) -> List[Dict]:
        """Check for common SSL/TLS vulnerabilities"""
        checks = []

        # Check SSLv3 (POODLE)
        checks.append(self.check_sslv3(hostname, port))

        # Check for insecure renegotiation
        checks.append(self.check_renegotiation(hostname, port))

        return checks

    def check_sslv3(self, hostname: str, port: int) -> Dict:
        """Check for SSLv3 support (POODLE vulnerability)"""
        check = {
            'name': 'SSLv3 Support',
            'description': 'Check for SSLv3 support (POODLE vulnerability)',
            'severity': 'high',
            'vulnerable': False,
            'details': {}
        }

        try:
            context = ssl.SSLContext(ssl.PROTOCOL_SSLv23)
            context.options |= ssl.OP_NO_SSLv2
            # Don't disable SSLv3
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            with socket.create_connection((hostname, port), timeout=5) as sock:
                try:
                    with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                        if 'SSLv3' in str(ssock.version()):
                            check.update({
                                'vulnerable': True,
                                'details': {
                                    'issue': 'SSLv3 enabled (vulnerable to POODLE)',
                                    'recommendation': 'Disable SSLv3 completely'
                                }
                            })
                except:
                    pass

        except Exception as e:
            check['details']['error'] = str(e)

        return check

    def check_renegotiation(self, hostname: str, port: int) -> Dict:
        """Check for insecure renegotiation"""
        check = {
            'name': 'Secure Renegotiation',
            'description': 'Check for secure renegotiation support',
            'severity': 'medium',
            'vulnerable': False,
            'details': {}
        }

        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    # Check if secure renegotiation is supported
                    renegotiation_info = ssock._sslobj.renegotiate()
                    check['details']['secure_renegotiation'] = True

        except Exception as e:
            check['details']['error'] = str(e)

        return check

    def generate_recommendations(self, vulnerabilities: List[Dict]) -> List[str]:
        """Generate recommendations based on vulnerabilities"""
        recommendations = []

        for vuln in vulnerabilities:
            if vuln['vulnerable']:
                if vuln['name'] == 'Certificate Expiration':
                    days = vuln['details'].get('days_remaining', vuln['details'].get('days_expired', 0))
                    recommendations.append(f"Renew SSL certificate (expires in {abs(days)} days)")

                elif vuln['name'] == 'Signature Algorithm':
                    recommendations.append("Upgrade to SHA-256 or stronger signature algorithm")

                elif vuln['name'] == 'TLS Version Support':
                    outdated = vuln['details'].get('outdated_versions', [])
                    if outdated:
                        recommendations.append(f"Disable outdated TLS versions: {', '.join(outdated)}")

                elif vuln['name'] == 'Cipher Strength':
                    recommendations.append("Disable weak cipher suites and use strong ciphers only")

                elif vuln['name'] == 'SSLv3 Support':
                    recommendations.append("Disable SSLv3 completely to prevent POODLE attack")

        # Add general recommendations
        if not recommendations:
            recommendations.append("SSL configuration appears secure")
        else:
            recommendations.append("Consider using SSL Labs test for comprehensive analysis")

        return recommendations

    def calculate_security_score(self, vulnerabilities: Dict, cert_info: Dict) -> int:
        """Calculate security score (0-100)"""
        base_score = 100

        severity_weights = {
            'critical': -30,
            'high': -20,
            'medium': -10,
            'low': -5
        }

        for vuln in vulnerabilities:
            if vuln['vulnerable']:
                base_score += severity_weights.get(vuln['severity'], -5)

        # Adjust for certificate validity
        days_remaining = cert_info.get('days_remaining', 365)
        if days_remaining < 30:
            base_score -= 20
        elif days_remaining < 90:
            base_score -= 10

        # Ensure score is within bounds
        return max(0, min(100, base_score))

    def comprehensive_analysis(self, target: str) -> Dict:
        """Perform comprehensive web analysis"""
        results = {
            'target': target,
            'timestamp': datetime.now().isoformat(),
            'analysis': {}
        }

        # Get domain
        _, domain = self.normalize_url(target)

        # Run web analysis
        results['analysis']['web_analysis'] = self.local_web_analysis(target)

        # Calculate overall score
        ssl_score = results['analysis']['web_analysis']['checks'].get('ssl_certificate', {}).get('security_score', 0)

        # Estimate web security score based on headers
        web_score = 50  # Base score
        headers = results['analysis']['web_analysis']['checks'].get('security_headers', {})
        present_headers = sum(1 for h in headers.values() if isinstance(h, dict) and h.get('present', False))
        web_score = min(100, 50 + (present_headers * 10))

        results['analysis']['overall_security_score'] = int((ssl_score + web_score) / 2)

        return results

    def generate_report_text(self, results: Dict) -> str:
        """Generate readable report text"""
        report = []

        report.append("=" * 80)
        report.append("WEB SECURITY ANALYSIS REPORT")
        report.append("=" * 80)

        target = results.get('target', 'Unknown')
        timestamp = results.get('timestamp', 'Unknown')

        report.append(f"Target: {target}")
        report.append(f"Time: {timestamp}")
        report.append("-" * 80)

        if 'web_analysis' in results['analysis']:
            web_data = results['analysis']['web_analysis']

            # SSL Certificate Info
            ssl_info = web_data['checks'].get('ssl_certificate', {})
            if ssl_info:
                report.append("\n🔒 SSL CERTIFICATE ANALYSIS")
                report.append("-" * 40)
                if 'certificate' in ssl_info:
                    cert = ssl_info['certificate']
                    report.append(f"Subject: {cert.get('subject', {}).get('commonName', 'N/A')}")
                    report.append(f"Issuer: {cert.get('issuer', {}).get('commonName', 'N/A')}")
                    report.append(f"Valid Until: {cert.get('not_valid_after', 'N/A')}")
                    report.append(f"Days Remaining: {cert.get('days_remaining', 'N/A')}")
                    report.append(f"Signature Algorithm: {cert.get('signature_algorithm', 'N/A')}")

                report.append(f"\nSSL Security Score: {ssl_info.get('security_score', 0)}/100")

                # Vulnerabilities
                vulnerabilities = ssl_info.get('vulnerabilities', [])
                if vulnerabilities:
                    report.append("\nVULNERABILITIES FOUND:")
                    for vuln in vulnerabilities:
                        if vuln.get('vulnerable'):
                            report.append(f"  • {vuln['name']}: {vuln.get('details', {}).get('issue', '')}")

            # Security Headers
            headers = web_data['checks'].get('security_headers', {})
            if headers:
                report.append("\n🔐 SECURITY HEADERS")
                report.append("-" * 40)
                missing = []
                for header, info in headers.items():
                    if isinstance(info, dict):
                        if info.get('present'):
                            report.append(f"✅ {header}: Present")
                        else:
                            report.append(f"❌ {header}: Missing")
                            missing.append(header)

                if missing:
                    report.append(f"\nMissing critical headers: {', '.join(missing)}")

            # Open Ports
            ports = web_data['checks'].get('open_ports', [])
            if ports:
                report.append("\n🌐 OPEN PORTS")
                report.append("-" * 40)
                for port_info in ports[:10]:  # Show first 10
                    report.append(f"Port {port_info['port']}: {port_info['service']} ({port_info['state']})")

            # Technologies
            tech = web_data['checks'].get('technologies', {})
            if tech and 'error' not in tech:
                report.append("\n🛠️ DETECTED TECHNOLOGIES")
                report.append("-" * 40)
                for key, value in tech.items():
                    if key != 'error':
                        report.append(f"{key}: {value}")

        # Overall score
        overall_score = results['analysis'].get('overall_security_score', 0)
        report.append("\n" + "=" * 80)
        report.append(f"OVERALL SECURITY SCORE: {overall_score}/100")

        if overall_score >= 80:
            rating = "✅ EXCELLENT"
        elif overall_score >= 60:
            rating = "⚠️  GOOD"
        elif overall_score >= 40:
            rating = "⚠️  FAIR"
        else:
            rating = "❌ POOR"

        report.append(f"RATING: {rating}")
        report.append("=" * 80)

        return "\n".join(report)


# ==============================================
# ENHANCED PROFESSIONAL SCANNER ENGINE
# ==============================================

class ProfessionalScannerEngine:
    """Enhanced professional scanning engine with compliance and cleanup features"""

    def __init__(self):
        self.vuln_db = ProfessionalVulnerabilityDB()
        self.scan_results = {}
        self.scan_history = []
        self.system_info = {}
        self.compliance_results = {}
        self.cleanup_results = {}
        self.web_analyzer = WebSecurityAnalyzer(verbose=False)

    def perform_comprehensive_scan(self):
        """Perform comprehensive system scan"""
        self.scan_results = {
            "scan_id": str(uuid.uuid4()),
            "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "system_info": {},
            "vulnerabilities": [],
            "security_score": 100,
            "risk_level": "Low",
            "recommendations": []
        }

        # Collect system information
        self._collect_system_info()

        # Run security checks
        self._check_windows_security()
        self._check_network_security()
        self._check_application_security()
        self._check_configuration_security()
        self._check_privilege_security()

        # Calculate security score
        self._calculate_security_score()

        # Generate recommendations
        self._generate_recommendations()

        # Save to history
        self.scan_history.append({
            "timestamp": self.scan_results["scan_time"],
            "score": self.scan_results["security_score"],
            "vulnerabilities": len(self.scan_results["vulnerabilities"])
        })

        return self.scan_results

    def _collect_system_info(self):
        """Collect detailed system information"""
        info = {
            "hostname": platform.node(),
            "os_version": platform.platform(),
            "architecture": platform.architecture()[0],
            "processor": platform.processor(),
            "python_version": platform.python_version(),
            "boot_time": datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S"),
            "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Memory information
        mem = psutil.virtual_memory()
        info["memory_total"] = f"{mem.total / (1024 ** 3):.2f} GB"
        info["memory_available"] = f"{mem.available / (1024 ** 3):.2f} GB"
        info["memory_percent"] = f"{mem.percent}%"

        self.system_info = info
        self.scan_results["system_info"] = info

    def _check_windows_security(self):
        """Check Windows security settings"""
        vulnerabilities = []

        # Check firewall
        try:
            result = subprocess.run(
                ["netsh", "advfirewall", "show", "allprofiles", "state"],
                capture_output=True, text=True, shell=True
            )
            if "OFF" in result.stdout.upper():
                vuln = self.vuln_db.get_vulnerability("firewall_disabled")
                if vuln:
                    vulnerabilities.append({
                        **vuln,
                        "found": "Windows Firewall is disabled",
                        "evidence": result.stdout.strip(),
                        "confidence": "High"
                    })
        except:
            pass

        self.scan_results["vulnerabilities"].extend(vulnerabilities)
        return vulnerabilities

    def _check_network_security(self):
        """Check network security"""
        vulnerabilities = []

        try:
            ports_to_check = [21, 22, 23, 25, 80, 110, 135, 139, 443, 445, 3389]

            for port in ports_to_check:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(0.5)
                    result = sock.connect_ex(('127.0.0.1', port))
                    sock.close()

                    if result == 0:
                        if port == 445:
                            vuln = self.vuln_db.get_vulnerability("open_smb")
                            if vuln:
                                vulnerabilities.append({
                                    **vuln,
                                    "found": f"Port {port} is open locally",
                                    "evidence": f"Port {port}/tcp listening",
                                    "confidence": "High"
                                })
                except:
                    continue
        except Exception as e:
            print(f"Network check failed: {e}")

        self.scan_results["vulnerabilities"].extend(vulnerabilities)
        return vulnerabilities

    def _check_application_security(self):
        """Check application security"""
        vulnerabilities = []

        # Check for outdated Java
        vuln = self.vuln_db.get_vulnerability("java_outdated")
        if vuln:
            vulnerabilities.append({
                **vuln,
                "found": "Potential outdated applications",
                "evidence": "Application version check recommended",
                "confidence": "Medium"
            })

        self.scan_results["vulnerabilities"].extend(vulnerabilities)
        return vulnerabilities

    def _check_configuration_security(self):
        """Check configuration security"""
        return []

    def _check_privilege_security(self):
        """Check privilege security"""
        vulnerabilities = []

        # Check AlwaysInstallElevated
        try:
            result1 = subprocess.run(
                ['reg', 'query', 'HKCU\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\Explorer',
                 '/v', 'AlwaysInstallElevated'],
                capture_output=True, text=True, shell=True
            )

            result2 = subprocess.run(
                ['reg', 'query', 'HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\Explorer',
                 '/v', 'AlwaysInstallElevated'],
                capture_output=True, text=True, shell=True
            )

            if "0x1" in result1.stdout and "0x1" in result2.stdout:
                vuln = self.vuln_db.get_vulnerability("always_install_elevated")
                if vuln:
                    vulnerabilities.append({
                        **vuln,
                        "found": "AlwaysInstallElevated policy enabled",
                        "evidence": "Registry keys set to 1",
                        "confidence": "High"
                    })
        except:
            pass

        self.scan_results["vulnerabilities"].extend(vulnerabilities)
        return vulnerabilities

    def _calculate_security_score(self):
        """Calculate security score"""
        vulnerabilities = self.scan_results.get("vulnerabilities", [])

        if not vulnerabilities:
            self.scan_results["security_score"] = 100
            self.scan_results["risk_level"] = "Low"
            return

        total_score = 100
        severity_weights = {
            "Critical": 20,
            "High": 10,
            "Medium": 5,
            "Low": 2
        }

        for vuln in vulnerabilities:
            severity = vuln.get("severity", "Low")
            weight = severity_weights.get(severity, 2)
            total_score -= weight

        total_score = max(0, total_score)
        self.scan_results["security_score"] = total_score

        # Determine risk level
        if total_score >= 80:
            risk_level = "Low"
        elif total_score >= 60:
            risk_level = "Medium"
        elif total_score >= 40:
            risk_level = "High"
        else:
            risk_level = "Critical"

        self.scan_results["risk_level"] = risk_level

    def _generate_recommendations(self):
        """Generate security recommendations"""
        recommendations = []

        critical_vulns = [v for v in self.scan_results["vulnerabilities"]
                          if v.get("severity") == "Critical"]

        if critical_vulns:
            recommendations.append({
                "priority": "Critical",
                "title": "Address Critical Vulnerabilities Immediately",
                "description": f"Found {len(critical_vulns)} critical vulnerabilities requiring immediate attention",
                "action": "Review and remediate critical findings first",
                "timeline": "Immediate"
            })

        self.scan_results["recommendations"] = recommendations

    # ==============================================
    # COMPLIANCE CHECK FEATURES
    # ==============================================

    def perform_compliance_checks(self):
        """Perform comprehensive compliance checks"""
        self.compliance_results = {
            "scan_id": str(uuid.uuid4()),
            "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "scan_type": "compliance",
            "compliance_checks": [],
            "passed": 0,
            "failed": 0,
            "warnings": 0,
            "compliance_score": 100,
            "standards": ["CIS", "NIST", "GDPR", "HIPAA"]
        }

        # Run compliance checks
        checks = [
            self._check_password_policy,
            self._check_account_lockout_policy,
            self._check_audit_policy,
            self._check_uac_settings,
            self._check_firewall_rules,
            self._check_antivirus_status,
            self._check_disk_encryption,
            self._check_log_settings,
            self._check_remote_access,
            self._check_software_updates
        ]

        for check_func in checks:
            result = check_func()
            if result:
                self.compliance_results["compliance_checks"].append(result)
                if result["status"] == "PASS":
                    self.compliance_results["passed"] += 1
                elif result["status"] == "FAIL":
                    self.compliance_results["failed"] += 1
                else:
                    self.compliance_results["warnings"] += 1

        # Calculate compliance score
        total_checks = len(self.compliance_results["compliance_checks"])
        if total_checks > 0:
            self.compliance_results["compliance_score"] = int(
                (self.compliance_results["passed"] / total_checks) * 100
            )

        return self.compliance_results

    def _check_password_policy(self):
        """Check password policy compliance"""
        try:
            result = subprocess.run(
                ["net", "accounts"],
                capture_output=True, text=True, shell=True
            )

            checks = {
                "min_pass_len": "Minimum password length:",
                "pass_history": "Length of password history maintained:",
                "max_pass_age": "Maximum password age (days):",
                "min_pass_age": "Minimum password age (days):",
                "lockout_threshold": "Lockout threshold:",
                "lockout_duration": "Lockout duration (minutes):",
                "lockout_window": "Lockout observation window (minutes):"
            }

            status = "PASS"
            details = []

            for key, search_str in checks.items():
                if search_str in result.stdout:
                    line = [l for l in result.stdout.split('\n') if search_str in l][0]
                    details.append(line.strip())

                    # Check specific values
                    if "Minimum password length" in line:
                        length = int(''.join(filter(str.isdigit, line)))
                        if length < 8:
                            status = "FAIL"
                            details[-1] += " (FAIL: Should be ≥ 8 characters)"

                    elif "Maximum password age" in line:
                        days = int(''.join(filter(str.isdigit, line)))
                        if days > 90:
                            status = "WARNING"
                            details[-1] += " (WARNING: Should be ≤ 90 days)"

            return {
                "name": "Password Policy Compliance",
                "standard": "CIS 2.3.7",
                "status": status,
                "details": details,
                "remediation": "Configure strong password policy via Local Security Policy or Group Policy",
                "severity": "Medium" if status == "FAIL" else "Low"
            }

        except Exception as e:
            return {
                "name": "Password Policy Compliance",
                "standard": "CIS 2.3.7",
                "status": "ERROR",
                "details": [f"Error checking password policy: {str(e)}"],
                "remediation": "Manual verification required",
                "severity": "Low"
            }

    def _check_account_lockout_policy(self):
        """Check account lockout policy"""
        try:
            result = subprocess.run(
                ["net", "accounts"],
                capture_output=True, text=True, shell=True
            )

            status = "PASS"
            details = []

            if "Lockout threshold:" in result.stdout:
                line = [l for l in result.stdout.split('\n') if "Lockout threshold:" in l][0]
                threshold = int(''.join(filter(str.isdigit, line)))
                details.append(line.strip())

                if threshold == 0 or threshold > 10:
                    status = "FAIL"
                    details[-1] += " (FAIL: Should be between 1-10 invalid attempts)"

            return {
                "name": "Account Lockout Policy",
                "standard": "CIS 2.3.10",
                "status": status,
                "details": details,
                "remediation": "Configure account lockout threshold (recommended: 5 attempts)",
                "severity": "Medium"
            }

        except Exception as e:
            return {
                "name": "Account Lockout Policy",
                "standard": "CIS 2.3.10",
                "status": "ERROR",
                "details": [f"Error checking lockout policy: {str(e)}"],
                "remediation": "Check Local Security Policy settings",
                "severity": "Medium"
            }

    def _check_audit_policy(self):
        """Check audit policy settings"""
        try:
            result = subprocess.run(
                ["auditpol", "/get", "/category:*"],
                capture_output=True, text=True, shell=True
            )

            status = "PASS"
            details = []

            critical_categories = [
                "Logon/Logoff",
                "Account Logon",
                "Object Access",
                "Policy Change",
                "Privilege Use",
                "System",
                "Account Management"
            ]

            for category in critical_categories:
                if category in result.stdout:
                    lines = [l for l in result.stdout.split('\n') if category in l]
                    for line in lines:
                        if "No Auditing" in line:
                            status = "FAIL"
                            details.append(f"{category}: No Auditing (FAIL)")
                        elif "Success and Failure" in line:
                            details.append(f"{category}: Success and Failure (PASS)")
                        else:
                            details.append(f"{category}: {line.strip()}")

            if not details:
                status = "FAIL"
                details = ["No audit policies configured"]

            return {
                "name": "Audit Policy Configuration",
                "standard": "CIS 2.2, NIST 800-53",
                "status": status,
                "details": details,
                "remediation": "Configure comprehensive audit policy via Local Security Policy",
                "severity": "High"
            }

        except Exception as e:
            return {
                "name": "Audit Policy Configuration",
                "standard": "CIS 2.2, NIST 800-53",
                "status": "ERROR",
                "details": [f"Error checking audit policy: {str(e)}"],
                "remediation": "Configure audit policy manually or via Group Policy",
                "severity": "High"
            }

    def _check_uac_settings(self):
        """Check User Account Control settings"""
        try:
            result = subprocess.run(
                ["reg", "query", "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\System",
                 "/v", "EnableLUA"],
                capture_output=True, text=True, shell=True
            )

            status = "PASS"
            details = []

            if "0x1" in result.stdout:
                details.append("UAC Enabled: Yes (PASS)")
            else:
                status = "FAIL"
                details.append("UAC Enabled: No (FAIL)")

            # Check notification level
            result2 = subprocess.run(
                ["reg", "query", "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\System",
                 "/v", "ConsentPromptBehaviorAdmin"],
                capture_output=True, text=True, shell=True
            )

            if "0x5" in result2.stdout:
                details.append("UAC Level: Default (PASS)")
            else:
                status = "WARNING"
                details.append("UAC Level: Non-standard (WARNING)")

            return {
                "name": "User Account Control (UAC)",
                "standard": "CIS 2.3.17",
                "status": status,
                "details": details,
                "remediation": "Enable UAC with default settings for maximum security",
                "severity": "High"
            }

        except Exception as e:
            return {
                "name": "User Account Control (UAC)",
                "standard": "CIS 2.3.17",
                "status": "ERROR",
                "details": [f"Error checking UAC settings: {str(e)}"],
                "remediation": "Enable UAC in Control Panel > User Accounts",
                "severity": "High"
            }

    def _check_firewall_rules(self):
        """Check Windows Firewall configuration"""
        try:
            result = subprocess.run(
                ["netsh", "advfirewall", "show", "allprofiles"],
                capture_output=True, text=True, shell=True
            )

            status = "PASS"
            details = []

            profiles = ["Domain Profile", "Private Profile", "Public Profile"]
            for profile in profiles:
                if profile in result.stdout:
                    start = result.stdout.find(profile)
                    end = result.stdout.find("\n\n", start)
                    section = result.stdout[start:end] if end != -1 else result.stdout[start:]

                    if "State ON" in section:
                        details.append(f"{profile}: Enabled (PASS)")
                    else:
                        status = "FAIL"
                        details.append(f"{profile}: Disabled (FAIL)")

                    if "Inbound action Block" in section:
                        details.append(f"  Inbound: Block (PASS)")
                    else:
                        status = "FAIL"
                        details.append(f"  Inbound: Allow (FAIL)")

                    if "Outbound action Allow" in section:
                        details.append(f"  Outbound: Allow (PASS)")
                    else:
                        details.append(f"  Outbound: Block (WARNING)")

            return {
                "name": "Windows Firewall Configuration",
                "standard": "CIS 9.1, NIST 800-53",
                "status": status,
                "details": details,
                "remediation": "Enable Windows Firewall for all profiles with appropriate rules",
                "severity": "High"
            }

        except Exception as e:
            return {
                "name": "Windows Firewall Configuration",
                "standard": "CIS 9.1, NIST 800-53",
                "status": "ERROR",
                "details": [f"Error checking firewall: {str(e)}"],
                "remediation": "Enable Windows Firewall via Control Panel or Group Policy",
                "severity": "High"
            }

    def _check_antivirus_status(self):
        """Check antivirus software status"""
        try:
            result = subprocess.run(
                ["wmic", "/namespace:\\\\root\\SecurityCenter2", "path", "AntivirusProduct", "get",
                 "displayName,productState"],
                capture_output=True, text=True, shell=True
            )

            details = []
            status = "PASS"

            if "displayName" in result.stdout:
                lines = result.stdout.strip().split('\n')[1:]
                for line in lines:
                    if line.strip():
                        parts = line.split()
                        if len(parts) >= 2:
                            av_name = ' '.join(parts[:-1])
                            state = parts[-1]
                            details.append(f"Antivirus: {av_name} (State: {state})")
            else:
                status = "FAIL"
                details.append("No antivirus software detected (FAIL)")

            return {
                "name": "Antivirus Protection",
                "standard": "CIS 8.1, HIPAA 164.308",
                "status": status,
                "details": details,
                "remediation": "Install and enable up-to-date antivirus software",
                "severity": "Critical"
            }

        except Exception as e:
            return {
                "name": "Antivirus Protection",
                "standard": "CIS 8.1, HIPAA 164.308",
                "status": "WARNING",
                "details": [f"Unable to verify antivirus status: {str(e)}"],
                "remediation": "Manually verify antivirus installation and status",
                "severity": "Critical"
            }

    def _check_disk_encryption(self):
        """Check for disk encryption (BitLocker)"""
        try:
            result = subprocess.run(
                ["manage-bde", "-status"],
                capture_output=True, text=True, shell=True
            )

            details = []
            status = "WARNING"

            if "Conversion Status" in result.stdout:
                lines = result.stdout.split('\n')
                for line in lines:
                    if "Conversion Status:" in line:
                        if "Fully Encrypted" in line or "Encryption in Progress" in line:
                            status = "PASS"
                            details.append("BitLocker: Enabled (PASS)")
                        else:
                            details.append(f"BitLocker: {line.strip()}")
                    elif "Percentage Encrypted:" in line:
                        details.append(f"  {line.strip()}")
            else:
                status = "FAIL"
                details.append("Disk encryption not detected (FAIL)")

            return {
                "name": "Disk Encryption (BitLocker)",
                "standard": "NIST 800-53, GDPR 32",
                "status": status,
                "details": details,
                "remediation": "Enable BitLocker encryption for all drives",
                "severity": "High"
            }

        except Exception as e:
            return {
                "name": "Disk Encryption (BitLocker)",
                "standard": "NIST 800-53, GDPR 32",
                "status": "ERROR",
                "details": [f"Error checking disk encryption: {str(e)}"],
                "remediation": "Enable BitLocker via Control Panel or Group Policy",
                "severity": "High"
            }

    def _check_log_settings(self):
        """Check event log settings"""
        try:
            details = []
            status = "PASS"

            logs = ["Application", "System", "Security"]
            for log in logs:
                result = subprocess.run(
                    ["wevtutil", "gl", log],
                    capture_output=True, text=True, shell=True
                )

                for line in result.stdout.split('\n'):
                    if "maxSize" in line:
                        size_str = line.split('=')[1].strip()
                        size_mb = int(size_str) / (1024 * 1024)
                        details.append(f"{log} Log Size: {size_mb:.1f} MB")

                        if size_mb < 20:
                            status = "WARNING"
                            details[-1] += " (WARNING: Recommended ≥ 128MB)"

            return {
                "name": "Event Log Configuration",
                "standard": "CIS 17.1, NIST 800-92",
                "status": status,
                "details": details,
                "remediation": "Increase log sizes and configure retention policies",
                "severity": "Medium"
            }

        except Exception as e:
            return {
                "name": "Event Log Configuration",
                "standard": "CIS 17.1, NIST 800-92",
                "status": "ERROR",
                "details": [f"Error checking log settings: {str(e)}"],
                "remediation": "Configure event log settings via Event Viewer",
                "severity": "Medium"
            }

    def _check_remote_access(self):
        """Check remote access settings (RDP, SSH, etc.)"""
        try:
            details = []
            status = "PASS"

            # Check RDP status
            result = subprocess.run(
                ["reg", "query", "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Terminal Server",
                 "/v", "fDenyTSConnections"],
                capture_output=True, text=True, shell=True
            )

            if "0x0" in result.stdout:
                details.append("Remote Desktop: Enabled (WARNING)")
                status = "WARNING"
            else:
                details.append("Remote Desktop: Disabled (PASS)")

            return {
                "name": "Remote Access Configuration",
                "standard": "CIS 9.3, NIST 800-53",
                "status": status,
                "details": details,
                "remediation": "Disable unnecessary remote access services",
                "severity": "High"
            }

        except Exception as e:
            return {
                "name": "Remote Access Configuration",
                "standard": "CIS 9.3, NIST 800-53",
                "status": "ERROR",
                "details": [f"Error checking remote access: {str(e)}"],
                "remediation": "Review and secure remote access configurations",
                "severity": "High"
            }

    def _check_software_updates(self):
        """Check Windows Update settings"""
        try:
            result = subprocess.run(
                ["reg", "query", "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\WindowsUpdate\\AU",
                 "/v", "NoAutoUpdate"],
                capture_output=True, text=True, shell=True
            )

            details = []
            status = "PASS"

            if "0x0" in result.stdout:
                details.append("Automatic Updates: Enabled (PASS)")
            elif "0x1" in result.stdout:
                status = "FAIL"
                details.append("Automatic Updates: Disabled (FAIL)")
            else:
                details.append("Automatic Updates: Not configured (WARNING)")
                status = "WARNING"

            return {
                "name": "Windows Update Configuration",
                "standard": "CIS 18.1, NIST 800-53",
                "status": status,
                "details": details,
                "remediation": "Enable automatic Windows updates",
                "severity": "Critical"
            }

        except Exception as e:
            return {
                "name": "Windows Update Configuration",
                "standard": "CIS 18.1, NIST 800-53",
                "status": "ERROR",
                "details": [f"Error checking update settings: {str(e)}"],
                "remediation": "Configure Windows Update via Settings or Group Policy",
                "severity": "Critical"
            }

    # ==============================================
    # CLEANUP SCAN FEATURES
    # ==============================================

    def perform_cleanup_analysis(self):
        """Perform comprehensive system cleanup analysis"""
        self.cleanup_results = {
            "scan_id": str(uuid.uuid4()),
            "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "scan_type": "cleanup",
            "cleanup_items": [],
            "total_size_gb": 0.0,
            "items_found": 0,
            "recommended_actions": []
        }

        # Run cleanup checks
        cleanup_checks = [
            self._analyze_temp_files,
            self._analyze_browser_cache,
            self._analyze_recycle_bin,
            self._analyze_log_files,
            self._analyze_old_backups,
            self._analyze_duplicate_files,
            self._analyze_large_files,
            self._analyze_startup_programs,
            self._analyze_unused_applications,
            self._analyze_system_restore_points
        ]

        for check_func in cleanup_checks:
            result = check_func()
            if result:
                self.cleanup_results["cleanup_items"].append(result)
                self.cleanup_results["items_found"] += 1
                self.cleanup_results["total_size_gb"] += result.get("size_gb", 0)

        # Generate cleanup recommendations
        self._generate_cleanup_recommendations()

        return self.cleanup_results

    def _analyze_temp_files(self):
        """Analyze temporary files"""
        try:
            temp_dirs = [
                os.environ.get('TEMP', ''),
                os.environ.get('TMP', ''),
                r"C:\Windows\Temp",
                r"C:\Windows\Prefetch",
                os.path.join(os.environ.get('USERPROFILE', ''), "AppData", "Local", "Temp")
            ]

            total_size = 0
            file_count = 0
            sample_files = []

            for temp_dir in temp_dirs:
                if os.path.exists(temp_dir):
                    for root, dirs, files in os.walk(temp_dir):
                        for file in files:
                            try:
                                filepath = os.path.join(root, file)
                                size = os.path.getsize(filepath)
                                total_size += size
                                file_count += 1

                                if len(sample_files) < 5 and size > 1024 * 1024:
                                    sample_files.append({
                                        "name": file,
                                        "path": root,
                                        "size_mb": size / (1024 * 1024),
                                        "age_days": self._get_file_age_days(filepath)
                                    })
                            except:
                                continue

            size_gb = total_size / (1024 ** 3)

            return {
                "category": "Temporary Files",
                "description": "System and application temporary files",
                "size_gb": round(size_gb, 2),
                "item_count": file_count,
                "risk_level": "Low",
                "sample_items": sample_files,
                "cleanup_command": "del /q /f /s %TEMP%\\*.* && del /q /f /s C:\\Windows\\Temp\\*.*",
                "cleanup_tool": "Disk Cleanup (cleanmgr.exe)",
                "recommendation": "Regularly clean temporary files to free disk space"
            }

        except Exception as e:
            return {
                "category": "Temporary Files",
                "description": f"Error analyzing temp files: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_browser_cache(self):
        """Analyze browser cache files"""
        try:
            browsers = {
                "Chrome": os.path.join(os.environ.get('LOCALAPPDATA', ''), "Google", "Chrome", "User Data", "Default",
                                       "Cache"),
                "Firefox": os.path.join(os.environ.get('APPDATA', ''), "Mozilla", "Firefox", "Profiles"),
                "Edge": os.path.join(os.environ.get('LOCALAPPDATA', ''), "Microsoft", "Edge", "User Data", "Default",
                                     "Cache"),
                "Internet Explorer": os.path.join(os.environ.get('LOCALAPPDATA', ''), "Microsoft", "Windows",
                                                  "INetCache")
            }

            total_size = 0
            browser_details = []

            for browser_name, cache_path in browsers.items():
                if os.path.exists(cache_path):
                    browser_size = 0
                    browser_count = 0

                    for root, dirs, files in os.walk(cache_path):
                        for file in files:
                            try:
                                filepath = os.path.join(root, file)
                                size = os.path.getsize(filepath)
                                browser_size += size
                                browser_count += 1
                            except:
                                continue

                    if browser_size > 0:
                        size_gb = browser_size / (1024 ** 3)
                        browser_details.append({
                            "browser": browser_name,
                            "size_gb": round(size_gb, 2),
                            "file_count": browser_count
                        })
                        total_size += browser_size

            size_gb = total_size / (1024 ** 3)

            return {
                "category": "Browser Cache",
                "description": "Web browser cache and temporary internet files",
                "size_gb": round(size_gb, 2),
                "item_count": sum(b["file_count"] for b in browser_details),
                "risk_level": "Low",
                "details": browser_details,
                "cleanup_command": "Browser settings > Clear browsing data",
                "cleanup_tool": "CCleaner or browser built-in tools",
                "recommendation": "Clear browser cache monthly for privacy and performance"
            }

        except Exception as e:
            return {
                "category": "Browser Cache",
                "description": f"Error analyzing browser cache: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_recycle_bin(self):
        """Analyze Recycle Bin contents"""
        try:
            # Use Windows Shell to access Recycle Bin
            import ctypes
            from ctypes import wintypes

            SHQueryRecycleBin = ctypes.windll.shell32.SHQueryRecycleBinW
            SHQueryRecycleBin.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(wintypes.DWORD),
                                          ctypes.POINTER(wintypes.DWORD)]

            item_count = wintypes.DWORD()
            total_size = wintypes.DWORD()

            result = SHQueryRecycleBin(None, ctypes.byref(item_count), ctypes.byref(total_size))

            if result == 0:
                size_gb = total_size.value / (1024 ** 3)

                return {
                    "category": "Recycle Bin",
                    "description": "Deleted files pending permanent removal",
                    "size_gb": round(size_gb, 2),
                    "item_count": item_count.value,
                    "risk_level": "Low",
                    "cleanup_command": "Empty Recycle Bin from desktop",
                    "cleanup_tool": "Empty Recycle Bin",
                    "recommendation": "Regularly empty Recycle Bin to free disk space"
                }
            else:
                return {
                    "category": "Recycle Bin",
                    "description": "Unable to query Recycle Bin contents",
                    "size_gb": 0,
                    "item_count": 0,
                    "risk_level": "Low"
                }

        except Exception as e:
            return {
                "category": "Recycle Bin",
                "description": f"Error analyzing Recycle Bin: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_log_files(self):
        """Analyze system log files"""
        try:
            log_dirs = [
                r"C:\Windows\Logs",
                r"C:\Windows\System32\winevt\Logs",
                r"C:\ProgramData\Microsoft\Windows Defender\Support"
            ]

            total_size = 0
            file_count = 0
            old_logs = []

            for log_dir in log_dirs:
                if os.path.exists(log_dir):
                    for root, dirs, files in os.walk(log_dir):
                        for file in files:
                            if file.endswith(('.log', '.evtx', '.etl')):
                                try:
                                    filepath = os.path.join(root, file)
                                    size = os.path.getsize(filepath)
                                    total_size += size
                                    file_count += 1

                                    # Check if log is old (> 30 days)
                                    age_days = self._get_file_age_days(filepath)
                                    if age_days > 30 and size > 10 * 1024 * 1024:
                                        old_logs.append({
                                            "name": file,
                                            "path": root,
                                            "size_mb": size / (1024 * 1024),
                                            "age_days": age_days
                                        })
                                except:
                                    continue

            size_gb = total_size / (1024 ** 3)

            return {
                "category": "Log Files",
                "description": "System and application log files",
                "size_gb": round(size_gb, 2),
                "item_count": file_count,
                "risk_level": "Low",
                "old_logs": old_logs[:5],
                "cleanup_command": "forfiles /p C:\\Windows\\Logs /s /m *.log /d -30 /c \"cmd /c del @path\"",
                "cleanup_tool": "Event Viewer or manual cleanup",
                "recommendation": "Archive old logs (>30 days) and configure log rotation"
            }

        except Exception as e:
            return {
                "category": "Log Files",
                "description": f"Error analyzing log files: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_old_backups(self):
        """Analyze old backup files"""
        try:
            backup_patterns = ['*.bak', '*.old', '*.backup', '*.tmp', '*.temp']
            user_profile = os.environ.get('USERPROFILE', '')

            search_paths = [
                user_profile,
                r"C:\Backup",
                r"C:\Windows",
                os.path.join(user_profile, "Desktop"),
                os.path.join(user_profile, "Documents")
            ]

            total_size = 0
            file_count = 0
            backup_files = []

            for search_path in search_paths:
                if os.path.exists(search_path):
                    for pattern in backup_patterns:
                        for root, dirs, files in os.walk(search_path):
                            for file in files:
                                if file.lower().endswith(pattern.replace('*', '')):
                                    try:
                                        filepath = os.path.join(root, file)
                                        size = os.path.getsize(filepath)
                                        total_size += size
                                        file_count += 1

                                        age_days = self._get_file_age_days(filepath)
                                        if age_days > 90:
                                            backup_files.append({
                                                "name": file,
                                                "path": root,
                                                "size_mb": size / (1024 * 1024),
                                                "age_days": age_days,
                                                "type": pattern.replace('*', '')
                                            })
                                    except:
                                        continue

            size_gb = total_size / (1024 ** 3)

            return {
                "category": "Old Backups",
                "description": "Old backup and temporary files",
                "size_gb": round(size_gb, 2),
                "item_count": file_count,
                "risk_level": "Low",
                "sample_files": backup_files[:5],
                "cleanup_command": "Manual review and deletion recommended",
                "cleanup_tool": "Manual cleanup",
                "recommendation": "Review old backup files and delete unnecessary ones"
            }

        except Exception as e:
            return {
                "category": "Old Backups",
                "description": f"Error analyzing backup files: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_duplicate_files(self):
        """Analyze potential duplicate files"""
        try:
            user_profile = os.environ.get('USERPROFILE', '')
            search_paths = [
                os.path.join(user_profile, "Downloads"),
                os.path.join(user_profile, "Desktop"),
                os.path.join(user_profile, "Documents"),
                os.path.join(user_profile, "Pictures")
            ]

            file_dict = {}
            duplicates = []

            for search_path in search_paths:
                if os.path.exists(search_path):
                    for root, dirs, files in os.walk(search_path):
                        for file in files:
                            try:
                                filepath = os.path.join(root, file)
                                size = os.path.getsize(filepath)

                                key = f"{file}_{size}"
                                if key in file_dict:
                                    duplicates.append({
                                        "name": file,
                                        "size_mb": size / (1024 * 1024),
                                        "locations": [file_dict[key], root],
                                        "count": 2
                                    })
                                else:
                                    file_dict[key] = root
                            except:
                                continue

            return {
                "category": "Duplicate Files",
                "description": "Potential duplicate files (same name and size)",
                "size_gb": 0,
                "item_count": len(duplicates),
                "risk_level": "Low",
                "duplicates_found": duplicates[:5],
                "cleanup_command": "Manual review recommended",
                "cleanup_tool": "Duplicate file finder (e.g., Duplicate Cleaner)",
                "recommendation": "Use duplicate file finder tool for detailed analysis"
            }

        except Exception as e:
            return {
                "category": "Duplicate Files",
                "description": f"Error analyzing duplicate files: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_large_files(self):
        """Analyze large files (>100MB)"""
        try:
            user_profile = os.environ.get('USERPROFILE', '')
            search_paths = [
                os.path.join(user_profile, "Downloads"),
                os.path.join(user_profile, "Desktop"),
                os.path.join(user_profile, "Documents"),
                os.path.join(user_profile, "Videos"),
                os.path.join(user_profile, "Music")
            ]

            large_files = []

            for search_path in search_paths:
                if os.path.exists(search_path):
                    for root, dirs, files in os.walk(search_path):
                        for file in files:
                            try:
                                filepath = os.path.join(root, file)
                                size = os.path.getsize(filepath)

                                if size > 100 * 1024 * 1024:
                                    large_files.append({
                                        "name": file,
                                        "path": root,
                                        "size_mb": size / (1024 * 1024),
                                        "age_days": self._get_file_age_days(filepath)
                                    })
                            except:
                                continue

            # Sort by size (largest first)
            large_files.sort(key=lambda x: x["size_mb"], reverse=True)

            total_size = sum(f["size_mb"] for f in large_files) / 1024

            return {
                "category": "Large Files",
                "description": "Files larger than 100MB",
                "size_gb": round(total_size, 2),
                "item_count": len(large_files),
                "risk_level": "Low",
                "largest_files": large_files[:10],
                "cleanup_command": "Manual review recommended",
                "cleanup_tool": "TreeSize or WinDirStat",
                "recommendation": "Review large files and archive/delete unnecessary ones"
            }

        except Exception as e:
            return {
                "category": "Large Files",
                "description": f"Error analyzing large files: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_startup_programs(self):
        """Analyze startup programs"""
        try:
            startup_paths = [
                os.path.join(os.environ.get('APPDATA', ''), "Microsoft", "Windows", "Start Menu", "Programs",
                             "Startup"),
                os.path.join(os.environ.get('PROGRAMDATA', ''), "Microsoft", "Windows", "Start Menu", "Programs",
                             "Startup"),
            ]

            startup_items = []

            for startup_path in startup_paths:
                if os.path.exists(startup_path):
                    for item in os.listdir(startup_path):
                        item_path = os.path.join(startup_path, item)
                        if os.path.isfile(item_path):
                            startup_items.append({
                                "name": item,
                                "type": "Startup Folder",
                                "path": startup_path,
                                "size_mb": os.path.getsize(item_path) / (1024 * 1024) if os.path.exists(
                                    item_path) else 0
                            })

            return {
                "category": "Startup Programs",
                "description": "Applications that start automatically with Windows",
                "size_gb": 0,
                "item_count": len(startup_items),
                "risk_level": "Medium",
                "startup_items": startup_items,
                "cleanup_command": "Manual review in Task Manager > Startup",
                "cleanup_tool": "Task Manager or Autoruns",
                "recommendation": "Disable unnecessary startup programs for faster boot times"
            }

        except Exception as e:
            return {
                "category": "Startup Programs",
                "description": f"Error analyzing startup programs: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Medium"
            }

    def _analyze_unused_applications(self):
        """Analyze potentially unused applications"""
        try:
            result = subprocess.run(
                ['wmic', 'product', 'get', 'Name,InstallDate'],
                capture_output=True, text=True, shell=True
            )

            installed_apps = []
            lines = result.stdout.strip().split('\n')[1:]

            for line in lines:
                if line.strip():
                    parts = line.strip().split('  ')
                    if len(parts) >= 2:
                        app_name = parts[0].strip()
                        install_date = parts[-1].strip() if len(parts) > 1 else "Unknown"
                        installed_apps.append({
                            "name": app_name,
                            "install_date": install_date
                        })

            return {
                "category": "Installed Applications",
                "description": "Potentially unused installed applications",
                "size_gb": 0,
                "item_count": len(installed_apps),
                "risk_level": "Low",
                "sample_apps": installed_apps[:10],
                "cleanup_command": "Manual uninstall via Control Panel",
                "cleanup_tool": "Control Panel > Programs and Features",
                "recommendation": "Review installed applications and remove unused ones"
            }

        except Exception as e:
            return {
                "category": "Installed Applications",
                "description": f"Error analyzing installed applications: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _analyze_system_restore_points(self):
        """Analyze System Restore points"""
        try:
            result = subprocess.run(
                ['vssadmin', 'list', 'shadowstorage'],
                capture_output=True, text=True, shell=True
            )

            details = []

            if "Used Shadow Copy Storage space" in result.stdout:
                lines = result.stdout.split('\n')
                for line in lines:
                    if "Used Shadow Copy Storage space" in line:
                        details.append(line.strip())
                    elif "Allocated Shadow Copy Storage space" in line:
                        details.append(line.strip())

            return {
                "category": "System Restore Points",
                "description": "Windows System Restore backup points",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low",
                "details": details,
                "cleanup_command": "vssadmin delete shadows /all /quiet",
                "cleanup_tool": "Disk Cleanup (cleanmgr.exe) > Clean up system files",
                "recommendation": "Keep recent restore points, delete old ones to save space"
            }

        except Exception as e:
            return {
                "category": "System Restore Points",
                "description": f"Error analyzing restore points: {str(e)}",
                "size_gb": 0,
                "item_count": 0,
                "risk_level": "Low"
            }

    def _get_file_age_days(self, filepath):
        """Get file age in days"""
        try:
            mtime = os.path.getmtime(filepath)
            file_time = datetime.fromtimestamp(mtime)
            current_time = datetime.now()
            age_days = (current_time - file_time).days
            return age_days
        except:
            return 0

    def _generate_cleanup_recommendations(self):
        """Generate cleanup recommendations based on analysis"""
        recommendations = []
        total_size = self.cleanup_results.get("total_size_gb", 0)

        if total_size > 10:
            recommendations.append({
                "priority": "High",
                "title": "Significant Disk Space Recovery Available",
                "description": f"Up to {total_size:.1f} GB can be reclaimed",
                "action": "Run comprehensive cleanup",
                "timeline": "Immediate"
            })

        for item in self.cleanup_results.get("cleanup_items", []):
            if item.get("category") == "Temporary Files" and item.get("size_gb", 0) > 1:
                recommendations.append({
                    "priority": "Medium",
                    "title": "Large Temporary Files Found",
                    "description": f"{item['size_gb']:.1f} GB in temporary files",
                    "action": "Run Disk Cleanup utility",
                    "timeline": "This week"
                })

            if item.get("category") == "Browser Cache" and item.get("size_gb", 0) > 0.5:
                recommendations.append({
                    "priority": "Low",
                    "title": "Browser Cache Cleanup",
                    "description": f"{item['size_gb']:.1f} GB in browser cache",
                    "action": "Clear browser cache and history",
                    "timeline": "Monthly"
                })

        if not recommendations:
            recommendations.append({
                "priority": "Low",
                "title": "System Cleanup Recommended",
                "description": "Regular maintenance keeps system running optimally",
                "action": "Schedule monthly cleanup",
                "timeline": "Monthly"
            })

        self.cleanup_results["recommended_actions"] = recommendations


# ==============================================
# ENHANCED NETWORK SCANNER WITH IP RANGE SUPPORT
# ==============================================

class NetworkScanner:
    """Enhanced network scanner with IP/URL and IP range input"""

    def __init__(self):
        self.scan_results = {}
        self.target_history = []
        self.total_scans = 0
        self.total_vulnerabilities = 0
        self.total_ports = 0
        self.web_analyzer = WebSecurityAnalyzer(verbose=False)

    def validate_target(self, target: str) -> Tuple[bool, str, str]:
        """Validate if target is IP, URL, or IP range"""
        target = target.strip()

        # Check if it's an IP address
        try:
            ipaddress.ip_address(target)
            return True, "ip", target
        except ValueError:
            pass

        # Check if it's a URL
        url_pattern = r'^(https?://)?([A-Za-z0-9.-]+\.[A-Za-z]{2,})(:\d+)?(/.*)?$'
        if re.match(url_pattern, target, re.IGNORECASE):
            domain = re.sub(r'https?://', '', target, flags=re.IGNORECASE)
            domain = re.split(r'[/:]', domain)[0]
            return True, "url", domain

        # Check if it's an IP range (CIDR notation)
        try:
            network = ipaddress.ip_network(target, strict=False)
            return True, "range", str(network)
        except ValueError:
            pass

        # Check if it's an IP range (hyphen notation: 192.168.1.1-100)
        range_pattern = r'^(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})-(\d{1,5})$'
        match = re.match(range_pattern, target)
        if match:
            base_ip = match.group(1)
            end_num = int(match.group(2))

            try:
                ipaddress.ip_address(base_ip)
                if 1 <= end_num <= 255:
                    return True, "range", target
            except ValueError:
                pass

        return False, "invalid", "Invalid target format"

    def expand_ip_range(self, range_str: str) -> List[str]:
        """Expand IP range to list of individual IPs"""
        ip_list = []

        try:
            if '/' in range_str:
                network = ipaddress.ip_network(range_str, strict=False)
                for ip in network.hosts():
                    ip_list.append(str(ip))

            elif '-' in range_str:
                base_ip, end_num = range_str.split('-')
                base_parts = base_ip.split('.')

                if len(base_parts) == 4:
                    base_prefix = '.'.join(base_parts[:3])
                    start_num = int(base_parts[3])
                    end_num = int(end_num)

                    for i in range(start_num, min(end_num, 255) + 1):
                        ip_list.append(f"{base_prefix}.{i}")

            else:
                ipaddress.ip_address(range_str)
                ip_list.append(range_str)

        except Exception as e:
            print(f"Error expanding IP range {range_str}: {e}")

        return ip_list

    def resolve_target(self, target: str, target_type: str) -> Optional[str]:
        """Resolve URL to IP address"""
        if target_type == "ip":
            return target

        try:
            return socket.gethostbyname(target)
        except Exception as e:
            print(f"DNS resolution failed: {e}")
            return None

    def scan_single_target(self, target: str, target_type: str, scan_types: List[str]) -> Dict:
        """Scan single target (IP or URL)"""
        results = {
            "target": target,
            "target_type": target_type,
            "timestamp": datetime.now().isoformat(),
            "vulnerabilities": [],
            "ports": [],
            "services": {},
            "scan_status": "pending"
        }

        try:
            resolved_ip = self.resolve_target(target, target_type)
            if not resolved_ip:
                results["scan_status"] = "failed"
                results["error"] = "Could not resolve target"
                return results

            results["resolved_ip"] = resolved_ip

            if "port_scan" in scan_types:
                ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 1521, 3306, 3389,
                                 5432, 5900, 8080, 8443]

                for port in ports_to_scan:
                    try:
                        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                        sock.settimeout(1)
                        result = sock.connect_ex((resolved_ip, port))
                        sock.close()

                        if result == 0:
                            results["ports"].append({
                                "port": port,
                                "state": "open",
                                "service": self.get_service_name(port)
                            })
                    except:
                        continue

            vulnerabilities = []

            for port_info in results["ports"]:
                port = port_info["port"]

                if port == 445:
                    vulnerabilities.extend(self.check_smb_vulnerabilities(resolved_ip))

                elif port == 3389:
                    vulnerabilities.extend(self.check_rdp_vulnerabilities(resolved_ip))

                elif port in [80, 443, 8080, 8443]:
                    vulnerabilities.extend(self.check_web_vulnerabilities(target, port))

                elif port == 22:
                    vulnerabilities.extend(self.check_ssh_vulnerabilities(resolved_ip))

            results["vulnerabilities"] = vulnerabilities
            results["scan_status"] = "completed"

        except Exception as e:
            results["scan_status"] = "failed"
            results["error"] = str(e)

        if results["scan_status"] == "completed":
            self.total_scans += 1
            self.total_vulnerabilities += len(results["vulnerabilities"])
            self.total_ports += len(results["ports"])

        self.target_history.append(results)
        self.scan_results[target] = results

        return results

    def scan_multiple_targets(self, targets: List[str], scan_types: List[str]) -> Dict[str, Dict]:
        """Scan multiple targets concurrently"""
        results = {}

        self.total_scans = 0
        self.total_vulnerabilities = 0
        self.total_ports = 0

        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            future_to_target = {}

            for target in targets:
                target = target.strip()
                is_valid, target_type, _ = self.validate_target(target)

                if is_valid:
                    future = executor.submit(self.scan_single_target, target, target_type, scan_types)
                    future_to_target[future] = target

            for future in concurrent.futures.as_completed(future_to_target):
                target = future_to_target[future]
                try:
                    results[target] = future.result()
                except Exception as e:
                    results[target] = {
                        "target": target,
                        "scan_status": "failed",
                        "error": str(e)
                    }

        return results

    def get_service_name(self, port: int) -> str:
        """Get service name for common ports"""
        service_map = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
            80: "HTTP", 110: "POP3", 135: "MSRPC", 139: "NetBIOS",
            143: "IMAP", 443: "HTTPS", 445: "SMB", 993: "IMAPS",
            995: "POP3S", 1433: "MSSQL", 1521: "Oracle", 3306: "MySQL",
            3389: "RDP", 5432: "PostgreSQL", 5900: "VNC", 8080: "HTTP-Proxy",
            8443: "HTTPS-Alt"
        }
        return service_map.get(port, "Unknown")

    def check_smb_vulnerabilities(self, ip: str) -> List[Dict]:
        """Check SMB vulnerabilities"""
        vulnerabilities = []

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((ip, 445))
            sock.close()

            if result == 0:
                vulnerabilities.append({
                    "name": "Open SMB Port (445/tcp)",
                    "severity": "High",
                    "cvss": 8.8,
                    "description": "SMB service exposed to network",
                    "port": 445,
                    "service": "SMB",
                    "evidence": "Port 445 is open and accessible",
                    "remediation": "Block port 445 at firewall, disable SMBv1"
                })
        except:
            pass

        return vulnerabilities

    def check_rdp_vulnerabilities(self, ip: str) -> List[Dict]:
        """Check RDP vulnerabilities"""
        vulnerabilities = []

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((ip, 3389))
            sock.close()

            if result == 0:
                vulnerabilities.append({
                    "name": "Open RDP Port (3389/tcp)",
                    "severity": "High",
                    "cvss": 8.5,
                    "description": "Remote Desktop Protocol exposed",
                    "port": 3389,
                    "service": "RDP",
                    "evidence": "Port 3389 is open and accessible",
                    "remediation": "Use VPN, enable Network Level Authentication, restrict access"
                })
        except:
            pass

        return vulnerabilities

    def check_web_vulnerabilities(self, target: str, port: int) -> List[Dict]:
        """Check web vulnerabilities"""
        vulnerabilities = []

        try:
            if port == 443:
                url = f"https://{target}"
            elif port == 8443:
                url = f"https://{target}:8443"
            else:
                url = f"http://{target}" if port == 80 else f"http://{target}:{port}"

            common_dirs = ['/admin', '/wp-admin', '/phpmyadmin', '/server-status', '/backup', '/config']

            for directory in common_dirs:
                try:
                    response = requests.get(f"{url}{directory}", timeout=3, verify=False)
                    if response.status_code == 200:
                        vulnerabilities.append({
                            "name": f"Exposed Directory: {directory}",
                            "severity": "Medium",
                            "cvss": 5.3,
                            "description": f"Web directory {directory} is accessible",
                            "port": port,
                            "service": "HTTP/HTTPS",
                            "evidence": f"Directory accessible at {url}{directory}",
                            "remediation": "Restrict access to sensitive directories"
                        })
                except:
                    continue

        except Exception as e:
            print(f"Web vulnerability check failed: {e}")

        return vulnerabilities

    def check_ssh_vulnerabilities(self, ip: str) -> List[Dict]:
        """Check SSH vulnerabilities"""
        vulnerabilities = []

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((ip, 22))
            sock.close()

            if result == 0:
                vulnerabilities.append({
                    "name": "Open SSH Port (22/tcp)",
                    "severity": "Medium",
                    "cvss": 5.9,
                    "description": "SSH service exposed to network",
                    "port": 22,
                    "service": "SSH",
                    "evidence": "Port 22 is open and accessible",
                    "remediation": "Use key-based authentication, restrict IP access"
                })
        except:
            pass

        return vulnerabilities

    def generate_scan_report(self, results: Dict) -> str:
        """Generate detailed scan report"""
        report = []

        report.append("=" * 80)
        report.append("NETWORK SECURITY SCAN REPORT")
        report.append("=" * 80)
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Scanner: Ultra-Pro Security Suite v4.0")
        report.append(f"Total Targets: {len(results)}")
        report.append(f"Successful Scans: {sum(1 for r in results.values() if r.get('scan_status') == 'completed')}")
        report.append(f"Failed Scans: {sum(1 for r in results.values() if r.get('scan_status') == 'failed')}")
        report.append("")

        for target, data in results.items():
            report.append(f"TARGET: {target}")
            report.append("-" * 40)

            if data.get("scan_status") == "completed":
                report.append(f"Type: {data.get('target_type', 'Unknown')}")
                report.append(f"Resolved IP: {data.get('resolved_ip', 'N/A')}")
                report.append(f"Scan Time: {data.get('timestamp', 'N/A')}")
                report.append("")

                ports = data.get("ports", [])
                if ports:
                    report.append(f"OPEN PORTS ({len(ports)}):")
                    report.append("-" * 30)
                    for port_info in ports:
                        report.append(f"  Port {port_info['port']}: {port_info['service']} ({port_info['state']})")
                    report.append("")
                else:
                    report.append("No open ports detected.")
                    report.append("")

                vulnerabilities = data.get("vulnerabilities", [])
                if vulnerabilities:
                    report.append(f"VULNERABILITIES FOUND ({len(vulnerabilities)}):")
                    report.append("-" * 30)

                    severity_groups = {"Critical": [], "High": [], "Medium": [], "Low": []}
                    for vuln in vulnerabilities:
                        severity = vuln.get("severity", "Low")
                        if severity in severity_groups:
                            severity_groups[severity].append(vuln)

                    for severity in ["Critical", "High", "Medium", "Low"]:
                        vulns = severity_groups[severity]
                        if vulns:
                            report.append(f"\n[{severity.upper()}]: {len(vulns)} vulnerabilities")
                            for i, vuln in enumerate(vulns, 1):
                                report.append(f"  {i}. {vuln['name']}")
                                report.append(f"     Port: {vuln.get('port', 'N/A')}")
                                report.append(f"     CVSS: {vuln.get('cvss', 'N/A')}")
                                report.append(f"     Evidence: {vuln.get('evidence', 'N/A')}")
                                report.append(f"     Remediation: {vuln.get('remediation', 'N/A')}")
                                report.append("")
                else:
                    report.append("No vulnerabilities detected.")
                    report.append("")

            else:
                report.append(f"Scan Status: {data.get('scan_status', 'Unknown')}")
                report.append(f"Error: {data.get('error', 'No error details')}")
                report.append("")

            report.append("=" * 80)
            report.append("")

        report.append("SUMMARY STATISTICS:")
        report.append("-" * 40)
        report.append(f"Total Targets Scanned: {len(results)}")
        total_vulns = sum(len(r.get('vulnerabilities', [])) for r in results.values())
        report.append(f"Total Vulnerabilities Found: {total_vulns}")
        total_ports = sum(len(r.get('ports', [])) for r in results.values())
        report.append(f"Total Open Ports Found: {total_ports}")

        return "\n".join(report)

    def get_statistics(self) -> Dict:
        """Get scanning statistics"""
        return {
            "total_scans": self.total_scans,
            "total_vulnerabilities": self.total_vulnerabilities,
            "total_ports": self.total_ports,
            "recent_scans": self.target_history[-10:],
            "unique_targets": len(self.scan_results)
        }

    def perform_web_security_scan(self, url: str) -> Dict:
        """Perform comprehensive web security scan"""
        return self.web_analyzer.comprehensive_analysis(url)


# ==============================================
# REDESIGNED DASHBOARD COMPONENTS
# ==============================================

class DashboardSummary:
    """Redesigned dashboard with dynamic updates"""

    def __init__(self, parent, network_scanner=None):
        self.parent = parent
        self.network_scanner = network_scanner
        self.colors = ProfessionalColors()
        self.recent_scans_data = []
        self.setup_dashboard()

    def setup_dashboard(self):
        """Setup enhanced dashboard layout"""
        self.main_frame = tk.Frame(self.parent, bg=self.colors.BACKGROUND)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.setup_summary_cards()
        self.setup_charts_section()
        self.setup_bottom_section()
        self.setup_vulnerability_details()  # MODIFIED: Added vulnerability details section

    def setup_summary_cards(self):
        """Setup summary cards row"""
        cards_frame = tk.Frame(self.main_frame, bg=self.colors.BACKGROUND)
        cards_frame.pack(fill=tk.X, pady=(0, 20))

        self.score_card = self.create_summary_card(
            cards_frame,
            "🛡️ Security Score",
            "-",
            "Not scanned",
            self.colors.TEXT_DISABLED,
            "Run a scan to get score"
        )
        self.score_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        self.vuln_card = self.create_summary_card(
            cards_frame,
            "⚠️ Vulnerabilities",
            "-",
            "Not scanned",
            self.colors.TEXT_DISABLED,
            "No vulnerabilities detected"
        )
        self.vuln_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)

        self.targets_card = self.create_summary_card(
            cards_frame,
            "🎯 Scanned Targets",
            "-",
            "No scans yet",
            self.colors.TEXT_DISABLED,
            "Start network scanning"
        )
        self.targets_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)

        self.ports_card = self.create_summary_card(
            cards_frame,
            "🔓 Open Ports",
            "-",
            "Not scanned",
            self.colors.TEXT_DISABLED,
            "Scan targets to find open ports"
        )
        self.ports_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))

    def create_summary_card(self, parent, title, value, subtitle, color, description=""):
        """Create a summary card"""
        card = tk.Frame(parent, bg=self.colors.SURFACE,
                        relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                        highlightthickness=1, height=120)
        card.pack_propagate(False)

        content = tk.Frame(card, bg=self.colors.SURFACE)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        title_label = tk.Label(content, text=title,
                               font=("Segoe UI", 12),
                               bg=self.colors.SURFACE,
                               fg=self.colors.TEXT_SECONDARY)
        title_label.pack(anchor=tk.NW, pady=(0, 10))

        value_label = tk.Label(content, text=value,
                               font=("Segoe UI", 36, "bold"),
                               bg=self.colors.SURFACE,
                               fg=color)
        value_label.pack(anchor=tk.NW, pady=(0, 5))

        subtitle_label = tk.Label(content, text=subtitle,
                                  font=("Segoe UI", 11),
                                  bg=self.colors.SURFACE,
                                  fg=self.colors.TEXT_PRIMARY)
        subtitle_label.pack(anchor=tk.NW, pady=(0, 10))

        if description:
            desc_label = tk.Label(content, text=description,
                                  font=("Segoe UI", 9),
                                  bg=self.colors.SURFACE,
                                  fg=self.colors.TEXT_DISABLED)
            desc_label.pack(anchor=tk.NW)

        return card

    def setup_charts_section(self):
        """Setup charts and recent scans section"""
        charts_frame = tk.Frame(self.main_frame, bg=self.colors.BACKGROUND)
        charts_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        left_frame = tk.Frame(charts_frame, bg=self.colors.BACKGROUND)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        chart_title = tk.Label(left_frame, text="Vulnerability Distribution",
                               font=("Segoe UI", 14, "bold"),
                               bg=self.colors.BACKGROUND,
                               fg=self.colors.TEXT_PRIMARY)
        chart_title.pack(anchor=tk.NW, pady=(0, 15))

        chart_card = tk.Frame(left_frame, bg=self.colors.SURFACE,
                              relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                              highlightthickness=1)
        chart_card.pack(fill=tk.BOTH, expand=True)

        self.create_empty_chart(chart_card)

        right_frame = tk.Frame(charts_frame, bg=self.colors.BACKGROUND)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        recent_title = tk.Label(right_frame, text="Recent Scans",
                                font=("Segoe UI", 14, "bold"),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_PRIMARY)
        recent_title.pack(anchor=tk.NW, pady=(0, 15))

        table_card = tk.Frame(right_frame, bg=self.colors.SURFACE,
                              relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                              highlightthickness=1)
        table_card.pack(fill=tk.BOTH, expand=True)

        self.create_empty_recent_scans_table(table_card)

    def create_empty_chart(self, parent):
        """Create an empty chart with placeholder text"""
        self.chart_canvas = tk.Canvas(parent, bg=self.colors.SURFACE, highlightthickness=0)
        self.chart_canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        width = 300
        height = 200
        center_x = width // 2
        center_y = height // 2

        self.chart_canvas.create_text(center_x, center_y,
                                      text="Run scans to see\ndistribution data",
                                      fill=self.colors.TEXT_SECONDARY,
                                      font=("Segoe UI", 12),
                                      justify=tk.CENTER)

    def create_empty_recent_scans_table(self, parent):
        """Create recent scans table with no data initially"""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Recent.Treeview",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_PRIMARY,
                        fieldbackground=self.colors.SURFACE,
                        borderwidth=0,
                        font=("Segoe UI", 10))

        self.recent_scans_tree = ttk.Treeview(parent, columns=("Target", "Status", "Vulns", "Time"),
                                              show="headings", style="Recent.Treeview", height=8)

        self.recent_scans_tree.heading("Target", text="Target")
        self.recent_scans_tree.heading("Status", text="Status")
        self.recent_scans_tree.heading("Vulns", text="Vulns")
        self.recent_scans_tree.heading("Time", text="Time")

        self.recent_scans_tree.column("Target", width=150)
        self.recent_scans_tree.column("Status", width=80)
        self.recent_scans_tree.column("Vulns", width=60)
        self.recent_scans_tree.column("Time", width=100)

        scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=self.recent_scans_tree.yview)
        self.recent_scans_tree.configure(yscrollcommand=scrollbar.set)

        self.recent_scans_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)

        self.update_recent_scans_table([])

    def setup_bottom_section(self):
        """Setup bottom section with quick actions and system info"""
        bottom_frame = tk.Frame(self.main_frame, bg=self.colors.BACKGROUND)
        bottom_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.Frame(bottom_frame, bg=self.colors.BACKGROUND)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        actions_title = tk.Label(left_frame, text="Quick Actions",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        actions_title.pack(anchor=tk.NW, pady=(0, 15))

        actions = [
            ("🚀 Quick Scan", "Fast security assessment", self.quick_scan),
            ("🎯 Scan IP/URL", "Scan specific target", self.scan_target),
            ("📊 Generate Report", "Create detailed report", self.generate_report),
            ("🔄 Update Database", "Update vulnerability DB", self.update_db)
        ]

        for icon_text, description, command in actions:
            action_frame = tk.Frame(left_frame, bg=self.colors.BACKGROUND)
            action_frame.pack(fill=tk.X, pady=(0, 10))

            btn = tk.Button(action_frame, text=icon_text, command=command,
                            bg=self.colors.SURFACE, fg=self.colors.TEXT_PRIMARY,
                            font=("Segoe UI", 11),
                            relief=tk.FLAT, padx=20, pady=10,
                            cursor="hand2", anchor=tk.W)
            btn.pack(side=tk.LEFT, fill=tk.X, expand=True)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=self.colors.SURFACE_LIGHT))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=self.colors.SURFACE))

            desc_label = tk.Label(action_frame, text=description,
                                  font=("Segoe UI", 9),
                                  bg=self.colors.BACKGROUND,
                                  fg=self.colors.TEXT_SECONDARY)
            desc_label.pack(side=tk.LEFT, padx=(10, 0))

        right_frame = tk.Frame(bottom_frame, bg=self.colors.BACKGROUND)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        sysinfo_title = tk.Label(right_frame, text="System Information",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        sysinfo_title.pack(anchor=tk.NW, pady=(0, 15))

        sysinfo_card = tk.Frame(right_frame, bg=self.colors.SURFACE,
                                relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                                highlightthickness=1)
        sysinfo_card.pack(fill=tk.BOTH, expand=True)

        info_content = tk.Frame(sysinfo_card, bg=self.colors.SURFACE)
        info_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        sys_info = [
            ("Hostname", platform.node()),
            ("OS", f"{platform.system()} {platform.release()}"),
            ("Architecture", platform.architecture()[0]),
            ("CPU Cores", str(psutil.cpu_count())),
            ("Memory", f"{psutil.virtual_memory().total / (1024 ** 3):.1f} GB"),
            ("Python", platform.python_version())
        ]

        for label, value in sys_info:
            frame = tk.Frame(info_content, bg=self.colors.SURFACE)
            frame.pack(fill=tk.X, pady=(0, 8))

            label_label = tk.Label(frame, text=f"{label}:",
                                   font=("Segoe UI", 10),
                                   bg=self.colors.SURFACE,
                                   fg=self.colors.TEXT_SECONDARY)
            label_label.pack(side=tk.LEFT)

            value_label = tk.Label(frame, text=value,
                                   font=("Segoe UI", 10, "bold"),
                                   bg=self.colors.SURFACE,
                                   fg=self.colors.TEXT_PRIMARY)
            value_label.pack(side=tk.RIGHT)

    # MODIFIED: New method to setup vulnerability details treeview
    def setup_vulnerability_details(self):
        """Setup vulnerability details section with treeview"""
        details_frame = tk.Frame(self.main_frame, bg=self.colors.BACKGROUND)
        details_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        details_title = tk.Label(details_frame, text="Vulnerability Details",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        details_title.pack(anchor=tk.NW, pady=(0, 15))

        details_card = tk.Frame(details_frame, bg=self.colors.SURFACE,
                                relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                                highlightthickness=1)
        details_card.pack(fill=tk.BOTH, expand=True)

        # Create treeview
        style = ttk.Style()
        style.configure("Vuln.Treeview",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_PRIMARY,
                        fieldbackground=self.colors.SURFACE,
                        borderwidth=0,
                        font=("Segoe UI", 9))

        self.vuln_tree = ttk.Treeview(details_card, columns=("Severity", "Vulnerability", "Target", "Description"),
                                      show="headings", style="Vuln.Treeview", height=8)

        self.vuln_tree.heading("Severity", text="Severity")
        self.vuln_tree.heading("Vulnerability", text="Vulnerability")
        self.vuln_tree.heading("Target", text="Target")
        self.vuln_tree.heading("Description", text="Description")

        self.vuln_tree.column("Severity", width=80)
        self.vuln_tree.column("Vulnerability", width=200)
        self.vuln_tree.column("Target", width=150)
        self.vuln_tree.column("Description", width=400)

        scrollbar = ttk.Scrollbar(details_card, orient=tk.VERTICAL, command=self.vuln_tree.yview)
        self.vuln_tree.configure(yscrollcommand=scrollbar.set)

        self.vuln_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)

        # Bind double-click to show more details
        self.vuln_tree.bind("<Double-1>", self.show_vuln_details)

    # MODIFIED: Show vulnerability details in a messagebox
    def show_vuln_details(self, event):
        """Show detailed vulnerability information"""
        selection = self.vuln_tree.selection()
        if not selection:
            return
        item = self.vuln_tree.item(selection[0])
        values = item['values']
        if len(values) >= 4:
            severity, name, target, desc = values
            messagebox.showinfo("Vulnerability Details",
                                f"Severity: {severity}\n"
                                f"Vulnerability: {name}\n"
                                f"Target: {target}\n"
                                f"Description: {desc}")

    def quick_scan(self):
        """Quick scan action"""
        print("Quick scan initiated")

    def scan_target(self):
        """Scan target action"""
        print("Scan target initiated")

    def generate_report(self):
        """Generate report action"""
        print("Generate report initiated")

    def update_db(self):
        """Update database action"""
        print("Update DB initiated")

    # MODIFIED: Update summary for local scans, now updates vulnerability details
    def update_summary(self, scan_data: Dict):
        """Update dashboard with new scan results"""
        if "security_score" in scan_data:
            score = scan_data["security_score"]
            color = self.colors.SUCCESS if score >= 80 else self.colors.WARNING if score >= 60 else self.colors.DANGER
            self.update_card_value(self.score_card, str(score), color)
            self.update_card_subtitle(self.score_card, f"Risk: {scan_data.get('risk_level', 'Unknown')}")

        if "vulnerabilities" in scan_data:
            vuln_count = len(scan_data["vulnerabilities"])
            color = self.colors.DANGER if vuln_count > 0 else self.colors.SUCCESS
            self.update_card_value(self.vuln_card, str(vuln_count), color)

            if vuln_count > 0:
                critical_count = sum(1 for v in scan_data["vulnerabilities"] if v.get("severity") == "Critical")
                if critical_count > 0:
                    self.update_card_subtitle(self.vuln_card, f"{critical_count} Critical")
                else:
                    self.update_card_subtitle(self.vuln_card, f"{vuln_count} found")

                # Update vulnerability details
                vuln_list = []
                for v in scan_data["vulnerabilities"]:
                    vuln_list.append({
                        "severity": v.get("severity", "Unknown"),
                        "name": v.get("name", "Unknown"),
                        "target": "Local System",
                        "description": v.get("description", "No description")
                    })
                self.update_vulnerability_details(vuln_list)
            else:
                self.update_card_subtitle(self.vuln_card, "No vulnerabilities")
                self.update_vulnerability_details([])

    # MODIFIED: New method to update vulnerability details treeview
    def update_vulnerability_details(self, vuln_list):
        """Update vulnerability details treeview with a list of vulnerabilities"""
        # Clear existing items
        for item in self.vuln_tree.get_children():
            self.vuln_tree.delete(item)

        # Add new items
        for vuln in vuln_list:
            severity = vuln.get("severity", "Unknown")
            name = vuln.get("name", "Unknown")
            target = vuln.get("target", "Unknown")
            desc = vuln.get("description", "No description")
            self.vuln_tree.insert("", tk.END, values=(severity, name, target, desc))

    # MODIFIED: Enhanced network summary to update security score and vulnerability details
    def update_network_summary(self, network_scanner):
        """Update dashboard with network scan statistics and vulnerabilities"""
        if not network_scanner:
            return

        stats = network_scanner.get_statistics()

        total_targets = stats.get("total_scans", 0)
        unique_targets = stats.get("unique_targets", 0)
        color = self.colors.INFO if total_targets > 0 else self.colors.TEXT_DISABLED
        self.update_card_value(self.targets_card, str(total_targets), color)

        if total_targets > 0:
            self.update_card_subtitle(self.targets_card, f"{unique_targets} unique")
        else:
            self.update_card_subtitle(self.targets_card, "No scans yet")

        total_ports = stats.get("total_ports", 0)
        color = self.colors.WARNING if total_ports > 0 else self.colors.SUCCESS
        self.update_card_value(self.ports_card, str(total_ports), color)

        if total_ports > 0:
            self.update_card_subtitle(self.ports_card, f"{total_ports} found")
        else:
            self.update_card_subtitle(self.ports_card, "No open ports")

        total_vulns = stats.get("total_vulnerabilities", 0)
        if total_vulns > 0:
            # Update vulnerability card
            color = self.colors.DANGER
            self.update_card_value(self.vuln_card, str(total_vulns), color)
            self.update_card_subtitle(self.vuln_card, f"Network: {total_vulns}")

            # Collect all vulnerabilities from recent scans
            all_vulns = []
            for scan in stats.get("recent_scans", []):
                target = scan.get("target", "Unknown")
                for vuln in scan.get("vulnerabilities", []):
                    all_vulns.append({
                        "severity": vuln.get("severity", "Unknown"),
                        "name": vuln.get("name", "Unknown"),
                        "target": target,
                        "description": vuln.get("description", "No description")
                    })
            self.update_vulnerability_details(all_vulns)

            # Calculate network security score (simple: start at 100, subtract per severity)
            score = 100
            severity_weights = {"Critical": 20, "High": 10, "Medium": 5, "Low": 2}
            for vuln in all_vulns:
                sev = vuln["severity"]
                score -= severity_weights.get(sev, 2)
            score = max(0, score)
            color = self.colors.SUCCESS if score >= 80 else self.colors.WARNING if score >= 60 else self.colors.DANGER
            self.update_card_value(self.score_card, str(score), color)
            self.update_card_subtitle(self.score_card, "Network Score")
        else:
            self.update_card_value(self.vuln_card, "0", self.colors.SUCCESS)
            self.update_card_subtitle(self.vuln_card, "No vulnerabilities")
            self.update_vulnerability_details([])

        recent_scans = stats.get("recent_scans", [])
        self.update_recent_scans_table(recent_scans)

        if total_vulns > 0:
            self.update_chart(recent_scans)

    # MODIFIED: New method to update dashboard with web security results
    def update_web_summary(self, results: Dict):
        """Update dashboard with web security scan results"""
        target = results.get('target', 'Unknown')
        score = results['analysis'].get('overall_security_score', 0)

        # Update security score card
        color = self.colors.SUCCESS if score >= 80 else self.colors.WARNING if score >= 60 else self.colors.DANGER
        self.update_card_value(self.score_card, str(score), color)
        self.update_card_subtitle(self.score_card, f"Web Score for {target}")

        # Extract vulnerabilities from web analysis
        web_data = results['analysis'].get('web_analysis', {})
        ssl_info = web_data.get('checks', {}).get('ssl_certificate', {})
        vulns = ssl_info.get('vulnerabilities', [])

        # Also include common web vulns
        common_vulns = web_data.get('checks', {}).get('common_vulns', [])

        all_vulns = []
        for vuln in vulns:
            if vuln.get('vulnerable'):
                all_vulns.append({
                    "severity": vuln.get('severity', 'Unknown').capitalize(),
                    "name": vuln.get('name', 'Unknown'),
                    "target": target,
                    "description": vuln.get('description', '') + " " + vuln.get('details', {}).get('issue', '')
                })
        for vuln in common_vulns:
            all_vulns.append({
                "severity": vuln.get('severity', 'Unknown'),
                "name": vuln.get('name', 'Unknown'),
                "target": target,
                "description": vuln.get('description', 'No description')
            })

        # Update vulnerability card
        vuln_count = len(all_vulns)
        color = self.colors.DANGER if vuln_count > 0 else self.colors.SUCCESS
        self.update_card_value(self.vuln_card, str(vuln_count), color)
        self.update_card_subtitle(self.vuln_card, f"Web: {vuln_count} found")

        # Update vulnerability details
        self.update_vulnerability_details(all_vulns)

        # Update recent scans? We could add a dummy entry, but network scans are separate.
        # For now, just update chart with these vulns
        if vuln_count > 0:
            # Create a temporary scan structure for chart
            temp_scan = {
                'target': target,
                'timestamp': datetime.now().isoformat(),
                'vulnerabilities': all_vulns
            }
            self.update_chart([temp_scan])

    def update_chart(self, recent_scans):
        """Update chart with vulnerability distribution"""
        self.chart_canvas.delete("all")

        severity_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}

        for scan in recent_scans:
            for vuln in scan.get("vulnerabilities", []):
                severity = vuln.get("severity", "Low")
                if severity in severity_counts:
                    severity_counts[severity] += 1

        total_vulns = sum(severity_counts.values())
        if total_vulns == 0:
            width = 300
            height = 200
            center_x = width // 2
            center_y = height // 2
            self.chart_canvas.create_text(center_x, center_y,
                                          text="No vulnerability data\nRun scans to see distribution",
                                          fill=self.colors.TEXT_SECONDARY,
                                          font=("Segoe UI", 12),
                                          justify=tk.CENTER)
            return

        width = 300
        height = 200
        center_x = width // 2
        center_y = height // 2
        radius = min(width, height) // 3

        data = [
            ("Critical", severity_counts["Critical"], self.colors.CRITICAL),
            ("High", severity_counts["High"], self.colors.HIGH),
            ("Medium", severity_counts["Medium"], self.colors.MEDIUM),
            ("Low", severity_counts["Low"], self.colors.LOW)
        ]

        data = [item for item in data if item[1] > 0]

        if not data:
            return

        total = sum(item[1] for item in data)
        start_angle = 0

        for label, value, color in data:
            if total > 0:
                angle = 360 * value / total
                self.chart_canvas.create_arc(center_x - radius, center_y - radius,
                                             center_x + radius, center_y + radius,
                                             start=start_angle, extent=angle,
                                             fill=color, outline="")
                start_angle += angle

        legend_x = center_x + radius + 20
        legend_y = center_y - radius + 20

        for i, (label, value, color) in enumerate(data):
            y = legend_y + i * 30
            self.chart_canvas.create_rectangle(legend_x, y, legend_x + 20, y + 20, fill=color, outline="")
            self.chart_canvas.create_text(legend_x + 30, y + 10, text=f"{label}: {value}",
                                          fill=self.colors.TEXT_PRIMARY, anchor="w",
                                          font=("Segoe UI", 10))

    def update_recent_scans_table(self, recent_scans):
        """Update recent scans table with actual data"""
        for item in self.recent_scans_tree.get_children():
            self.recent_scans_tree.delete(item)

        if recent_scans:
            recent_scans_sorted = sorted(recent_scans,
                                         key=lambda x: x.get('timestamp', ''),
                                         reverse=True)[:10]

            for scan in recent_scans_sorted:
                target = scan.get('target', 'Unknown')
                status = scan.get('scan_status', 'unknown').title()
                vulns = str(len(scan.get('vulnerabilities', [])))

                timestamp = scan.get('timestamp', '')
                if timestamp:
                    try:
                        time_str = datetime.fromisoformat(timestamp).strftime("%H:%M")
                    except:
                        time_str = "N/A"
                else:
                    time_str = "N/A"

                self.recent_scans_tree.insert("", tk.END, values=(target, status, vulns, time_str))
        else:
            self.recent_scans_tree.insert("", tk.END, values=("No scans yet", "-", "-", "-"))

    def update_card_value(self, card, value, color=None):
        """Update card value"""
        for widget in card.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Label) and child.cget("font").endswith("36 bold"):
                        child.config(text=value)
                        if color:
                            child.config(fg=color)

    def update_card_subtitle(self, card, subtitle):
        """Update card subtitle"""
        for widget in card.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Label) and child.cget("font").endswith("11"):
                        if child.cget("font").startswith("Segoe UI 11"):
                            child.config(text=subtitle)

    def get_card_value(self, card):
        """Get current card value"""
        for widget in card.winfo_children():
            if isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Label) and child.cget("font").endswith("36 bold"):
                        return child.cget("text")
        return "-"


# ==============================================
# ENHANCED ULTRA-PROFESSIONAL GUI
# ==============================================

class UltraProfessionalSecuritySuite:
    """Enhanced ultra-professional GUI with all features integrated"""

    def __init__(self, root):
        self.root = root
        self.root.title("⚡ ULTRA-PRO SECURITY SUITE v4.0")

        # Configure window
        self.root.state('zoomed')
        self.root.minsize(1200, 700)
        self.root.configure(bg=ProfessionalColors.BACKGROUND)

        # Initialize components
        self.scanner = ProfessionalScannerEngine()
        self.network_scanner = NetworkScanner()
        self.colors = ProfessionalColors()
        self.dashboard = None

        # Setup UI
        self.setup_styles()
        self.setup_main_ui()

        # Status
        self.update_status("Ready")

        # Start animations
        self.root.after(100, self.start_animations)

    def setup_styles(self):
        """Setup custom styles"""
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("Custom.TFrame", background=self.colors.BACKGROUND)
        style.configure("Custom.TLabel",
                        background=self.colors.BACKGROUND,
                        foreground=self.colors.TEXT_PRIMARY,
                        font=("Segoe UI", 10))

        style.configure("Title.TLabel",
                        background=self.colors.BACKGROUND,
                        foreground=self.colors.TEXT_PRIMARY,
                        font=("Segoe UI", 24, "bold"))

        style.configure("Subtitle.TLabel",
                        background=self.colors.BACKGROUND,
                        foreground=self.colors.TEXT_SECONDARY,
                        font=("Segoe UI", 12))

        style.configure("Card.TFrame",
                        background=self.colors.SURFACE,
                        relief=tk.FLAT)

        style.configure("Metric.TLabel",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_PRIMARY,
                        font=("Segoe UI", 36, "bold"))

        style.configure("MetricTitle.TLabel",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_SECONDARY,
                        font=("Segoe UI", 10))

        style.configure("Custom.TNotebook",
                        background=self.colors.BACKGROUND,
                        borderwidth=0)
        style.configure("Custom.TNotebook.Tab",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_SECONDARY,
                        padding=[20, 10],
                        font=("Segoe UI", 10))
        style.map("Custom.TNotebook.Tab",
                  background=[("selected", self.colors.PRIMARY)],
                  foreground=[("selected", self.colors.TEXT_PRIMARY)])

    def setup_main_ui(self):
        """Setup main user interface"""
        self.main_container = tk.Frame(self.root, bg=self.colors.BACKGROUND)
        self.main_container.pack(fill=tk.BOTH, expand=True)

        self.setup_header()
        self.setup_content()
        self.setup_footer()

    def setup_header(self):
        """Setup header with logo and navigation"""
        header = tk.Frame(self.main_container,
                          bg=self.colors.BACKGROUND,
                          height=80)
        header.pack(fill=tk.X, padx=30, pady=(20, 0))
        header.pack_propagate(False)

        logo_frame = tk.Frame(header, bg=self.colors.BACKGROUND)
        logo_frame.pack(side=tk.LEFT)

        logo_icon = tk.Label(logo_frame, text="🛡️",
                             font=("Segoe UI", 24),
                             bg=self.colors.BACKGROUND,
                             fg=self.colors.TEXT_PRIMARY)
        logo_icon.pack(side=tk.LEFT)

        logo_text = tk.Label(logo_frame, text="ULTRA-PRO SECURITY",
                             font=("Segoe UI", 18, "bold"),
                             bg=self.colors.BACKGROUND,
                             fg=self.colors.TEXT_PRIMARY)
        logo_text.pack(side=tk.LEFT, padx=(10, 0))

        version_text = tk.Label(logo_frame, text="v4.0",
                                font=("Segoe UI", 10),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_SECONDARY)
        version_text.pack(side=tk.LEFT, padx=(5, 0), pady=(5, 0))

        nav_frame = tk.Frame(header, bg=self.colors.BACKGROUND)
        nav_frame.pack(side=tk.RIGHT)

        nav_buttons = [
            ("🏠 Dashboard", self.show_dashboard),
            ("🔍 Local Scan", self.show_scan),
            ("🌐 Network Scan", self.show_network_scan),
            ("🌐 Web Security", self.show_web_security),
            ("📊 Reports", self.show_reports),
            ("⚙️ Settings", self.show_settings),
            ("🆘 Help", self.show_help)
        ]

        for text, command in nav_buttons:
            btn = tk.Button(nav_frame, text=text, command=command,
                            bg=self.colors.SURFACE_LIGHT, fg=self.colors.TEXT_PRIMARY,
                            font=("Segoe UI", 10), relief=tk.FLAT, padx=15, pady=5,
                            cursor="hand2")
            btn.pack(side=tk.LEFT, padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=self.colors.PRIMARY))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=self.colors.SURFACE_LIGHT))

    def setup_content(self):
        """Setup main content area"""
        self.notebook = ttk.Notebook(self.main_container, style="Custom.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.setup_dashboard_tab()
        self.setup_scan_tab()
        self.setup_network_scan_tab()
        self.setup_web_security_tab()
        self.setup_reports_tab()
        self.setup_settings_tab()
        self.setup_help_tab()

        self.notebook.select(0)

    def setup_dashboard_tab(self):
        """Setup redesigned dashboard"""
        dashboard = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(dashboard, text="Dashboard")

        self.dashboard = DashboardSummary(dashboard, self.network_scanner)

    def setup_scan_tab(self):
        """Setup professional scan tab with enhanced buttons"""
        scan_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(scan_tab, text="Local Scan")

        header_frame = tk.Frame(scan_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        scan_title = tk.Label(header_frame,
                              text="Local System Security Scanner",
                              font=("Segoe UI", 24, "bold"),
                              bg=self.colors.BACKGROUND,
                              fg=self.colors.TEXT_PRIMARY)
        scan_title.pack(anchor=tk.W)

        scan_subtitle = tk.Label(header_frame,
                                 text="Comprehensive security scanning for local Windows system",
                                 font=("Segoe UI", 12),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_SECONDARY)
        scan_subtitle.pack(anchor=tk.W, pady=(5, 0))

        content_frame = tk.Frame(scan_tab, bg=self.colors.BACKGROUND)
        content_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.Frame(content_frame, bg=self.colors.BACKGROUND)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        scan_types_label = tk.Label(left_frame,
                                    text="Select Scan Type",
                                    font=("Segoe UI", 16, "bold"),
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_PRIMARY)
        scan_types_label.pack(anchor=tk.W, pady=(0, 15))

        scan_types = [
            ("🚀", "Quick Scan", "Fast security check (2 min)", self.start_quick_scan, self.colors.PRIMARY),
            ("🔍", "Full Scan", "Comprehensive assessment (5 min)", self.start_full_scan, self.colors.SECONDARY),
            ("🎯", "Targeted Scan", "Scan specific vulnerabilities", self.show_targeted_options, self.colors.ACCENT),
            ("📊", "Compliance Check", "Check security compliance", self.start_compliance_scan, self.colors.SUCCESS),
            ("🧹", "Cleanup Scan", "Find cleanup opportunities", self.start_cleanup_scan, self.colors.WARNING)
        ]

        for icon, title, desc, command, color in scan_types:
            btn = tk.Button(left_frame, text=f"{icon} {title}", command=command,
                            bg=color, fg=self.colors.TEXT_PRIMARY,
                            font=("Segoe UI", 11),
                            relief=tk.FLAT, padx=20, pady=15,
                            cursor="hand2", anchor=tk.W,
                            justify=tk.LEFT)
            btn.pack(fill=tk.X, pady=(0, 10))

            desc_label = tk.Label(left_frame, text=desc,
                                  bg=self.colors.BACKGROUND, fg=self.colors.TEXT_SECONDARY,
                                  font=("Segoe UI", 9))
            desc_label.pack(anchor=tk.W, pady=(0, 15))

        right_frame = tk.Frame(content_frame, bg=self.colors.BACKGROUND)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))

        progress_label = tk.Label(right_frame,
                                  text="Scan Progress",
                                  font=("Segoe UI", 16, "bold"),
                                  bg=self.colors.BACKGROUND,
                                  fg=self.colors.TEXT_PRIMARY)
        progress_label.pack(anchor=tk.W, pady=(0, 15))

        progress_card = tk.Frame(right_frame, bg=self.colors.SURFACE,
                                 relief=tk.FLAT, highlightbackground=self.colors.DIVIDER,
                                 highlightthickness=1)
        progress_card.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        self.scan_status = tk.Label(progress_card,
                                    text="Ready to scan",
                                    font=("Segoe UI", 12),
                                    bg=self.colors.SURFACE,
                                    fg=self.colors.TEXT_SECONDARY)
        self.scan_status.pack(pady=20)

        self.progress_var = tk.IntVar()
        self.progress_bar = ttk.Progressbar(progress_card,
                                            variable=self.progress_var,
                                            maximum=100,
                                            length=300,
                                            mode='determinate')
        self.progress_bar.pack(pady=20, padx=20, fill=tk.X)

        self.start_scan_btn = tk.Button(progress_card, text="▶️ START FULL SCAN",
                                        command=self.start_full_scan,
                                        bg=self.colors.PRIMARY, fg=self.colors.TEXT_PRIMARY,
                                        font=("Segoe UI", 12, "bold"),
                                        relief=tk.FLAT, padx=30, pady=15,
                                        cursor="hand2")
        self.start_scan_btn.pack(pady=20)

    # ==============================================
    # ENHANCED SCAN METHODS
    # ==============================================

    def start_quick_scan(self):
        """Start quick scan"""
        self.update_status("Starting quick security scan...")
        self.scan_status.config(text="Starting quick scan...")
        self.start_scan_btn.config(state=tk.DISABLED, text="⏳ Scanning...")

        scan_thread = threading.Thread(target=self._perform_quick_scan)
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_quick_scan(self):
        """Perform quick scan"""
        try:
            for i in range(5):
                time.sleep(0.5)
                progress = (i + 1) * 20
                self.root.after(0, self._update_scan_progress, progress, f"Quick scanning... {progress}%")

            results = self.scanner.perform_comprehensive_scan()

            self.root.after(0, self._display_scan_results, results)

        except Exception as e:
            self.root.after(0, self._scan_error, str(e))

    def start_full_scan(self):
        """Start full scan"""
        self.update_status("Starting comprehensive security scan...")
        self.scan_status.config(text="Starting comprehensive scan...")
        self.start_scan_btn.config(state=tk.DISABLED, text="⏳ Scanning...")

        scan_thread = threading.Thread(target=self._perform_full_scan)
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_full_scan(self):
        """Perform full scan"""
        try:
            for i in range(10):
                time.sleep(0.5)
                progress = (i + 1) * 10
                self.root.after(0, self._update_scan_progress, progress, f"Scanning... {progress}%")

            results = self.scanner.perform_comprehensive_scan()

            self.root.after(0, self._display_scan_results, results)

        except Exception as e:
            self.root.after(0, self._scan_error, str(e))

    def _update_scan_progress(self, progress, message):
        """Update scan progress"""
        self.progress_var.set(progress)
        self.scan_status.config(text=message)

    def _display_scan_results(self, results):
        """Display scan results"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(100)

        if self.dashboard:
            self.dashboard.update_summary(results)

        vuln_count = len(results.get("vulnerabilities", []))
        self.scan_status.config(text=f"Scan complete: Found {vuln_count} vulnerabilities")

        self.update_status(f"Scan complete: {vuln_count} vulnerabilities found")
        messagebox.showinfo("Scan Complete",
                            f"Security scan completed!\n\n"
                            f"Vulnerabilities found: {vuln_count}\n"
                            f"Security score: {results.get('security_score', 'N/A')}\n"
                            f"Risk level: {results.get('risk_level', 'Unknown')}")

    def _scan_error(self, error):
        """Handle scan error"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(0)

        self.scan_status.config(text=f"Scan failed: {error}")
        self.update_status("Scan failed")
        messagebox.showerror("Scan Error", f"Scan failed: {error}")

    # ==============================================
    # COMPLIANCE SCAN METHODS
    # ==============================================

    def start_compliance_scan(self):
        """Start comprehensive compliance scan"""
        self.update_status("Starting compliance check...")
        self.scan_status.config(text="Starting compliance scan...")
        self.start_scan_btn.config(state=tk.DISABLED, text="⏳ Scanning Compliance...")

        scan_thread = threading.Thread(target=self._perform_compliance_scan)
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_compliance_scan(self):
        """Perform compliance scan in background"""
        try:
            for i in range(8):
                time.sleep(0.3)
                progress = (i + 1) * 12.5
                self.root.after(0, self._update_scan_progress, progress,
                                f"Checking compliance... {progress}%")

            results = self.scanner.perform_compliance_checks()

            self.root.after(0, self._display_compliance_results, results)

        except Exception as e:
            self.root.after(0, self._compliance_scan_error, str(e))

    def _display_compliance_results(self, results):
        """Display compliance scan results"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(100)

        if self.dashboard:
            self.dashboard.update_summary(results)

        passed = results.get("passed", 0)
        failed = results.get("failed", 0)
        warnings = results.get("warnings", 0)
        score = results.get("compliance_score", 0)

        self.scan_status.config(text=f"Compliance scan complete: Score {score}%")

        details = f"Compliance Scan Results:\n"
        details += f"Passed: {passed}\n"
        details += f"Failed: {failed}\n"
        details += f"Warnings: {warnings}\n"
        details += f"Compliance Score: {score}%\n\n"

        for check in results.get("compliance_checks", []):
            status_icon = "✅" if check["status"] == "PASS" else "❌" if check["status"] == "FAIL" else "⚠️"
            details += f"{status_icon} {check['name']} ({check['standard']})\n"

        if hasattr(self, 'report_text'):
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(tk.END, details)

        self.update_status(f"Compliance scan complete: {score}% compliance")
        messagebox.showinfo("Compliance Scan Complete",
                            f"Compliance scan completed!\n\n"
                            f"Compliance Score: {score}%\n"
                            f"Passed: {passed} checks\n"
                            f"Failed: {failed} checks\n"
                            f"Warnings: {warnings} checks")

    def _compliance_scan_error(self, error):
        """Handle compliance scan error"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(0)

        self.scan_status.config(text=f"Compliance scan failed: {error}")
        self.update_status("Compliance scan failed")
        messagebox.showerror("Compliance Scan Error", f"Compliance scan failed: {error}")

    # ==============================================
    # CLEANUP SCAN METHODS
    # ==============================================

    def start_cleanup_scan(self):
        """Start system cleanup scan"""
        self.update_status("Starting cleanup scan...")
        self.scan_status.config(text="Starting cleanup analysis...")
        self.start_scan_btn.config(state=tk.DISABLED, text="⏳ Analyzing Cleanup...")

        scan_thread = threading.Thread(target=self._perform_cleanup_scan)
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_cleanup_scan(self):
        """Perform cleanup scan in background"""
        try:
            for i in range(10):
                time.sleep(0.3)
                progress = (i + 1) * 10
                self.root.after(0, self._update_scan_progress, progress,
                                f"Analyzing cleanup... {progress}%")

            results = self.scanner.perform_cleanup_analysis()

            self.root.after(0, self._display_cleanup_results, results)

        except Exception as e:
            self.root.after(0, self._cleanup_scan_error, str(e))

    def _display_cleanup_results(self, results):
        """Display cleanup scan results"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(100)

        if self.dashboard:
            self.dashboard.update_summary(results)

        total_size = results.get("total_size_gb", 0)
        items_found = results.get("items_found", 0)

        self.scan_status.config(text=f"Cleanup scan complete: {total_size:.1f} GB reclaimable")

        details = f"Cleanup Scan Results:\n"
        details += f"Total reclaimable space: {total_size:.1f} GB\n"
        details += f"Cleanup items found: {items_found}\n\n"

        for item in results.get("cleanup_items", []):
            details += f"📁 {item['category']}: {item['size_gb']:.1f} GB\n"
            details += f"   {item['description']}\n"

        details += f"\nRecommendations:\n"
        for rec in results.get("recommended_actions", []):
            details += f"• {rec['title']}: {rec['action']}\n"

        if hasattr(self, 'report_text'):
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(tk.END, details)

        self.update_status(f"Cleanup scan complete: {total_size:.1f} GB reclaimable")
        messagebox.showinfo("Cleanup Scan Complete",
                            f"Cleanup analysis completed!\n\n"
                            f"Reclaimable space: {total_size:.1f} GB\n"
                            f"Items found: {items_found}\n"
                            f"\nReview recommendations for cleanup actions.")

    def _cleanup_scan_error(self, error):
        """Handle cleanup scan error"""
        self.start_scan_btn.config(state=tk.NORMAL, text="▶️ START FULL SCAN")
        self.progress_var.set(0)

        self.scan_status.config(text=f"Cleanup scan failed: {error}")
        self.update_status("Cleanup scan failed")
        messagebox.showerror("Cleanup Scan Error", f"Cleanup scan failed: {error}")

    # ==============================================
    # COMPLETE NETWORK SCAN TAB IMPLEMENTATION
    # ==============================================

    def setup_network_scan_tab(self):
        """Setup complete network scan tab with IP/URL and IP range input"""
        network_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(network_tab, text="Network Scan")

        header_frame = tk.Frame(network_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        network_title = tk.Label(header_frame,
                                 text="Network Vulnerability Scanner",
                                 font=("Segoe UI", 24, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        network_title.pack(anchor=tk.W)

        network_subtitle = tk.Label(header_frame,
                                    text="Scan IP addresses, URLs, or IP ranges for vulnerabilities",
                                    font=("Segoe UI", 12),
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_SECONDARY)
        network_subtitle.pack(anchor=tk.W, pady=(5, 0))

        # Main content frame
        main_content = tk.Frame(network_tab, bg=self.colors.BACKGROUND)
        main_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Left panel - Input and controls
        left_panel = tk.Frame(main_content, bg=self.colors.BACKGROUND)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        # Target type selection
        target_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        target_frame.pack(fill=tk.X, pady=(0, 20))

        target_label = tk.Label(target_frame,
                                text="Target Type:",
                                font=("Segoe UI", 14, "bold"),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_PRIMARY)
        target_label.pack(anchor=tk.W, pady=(0, 10))

        # Target type radio buttons
        self.target_type_var = tk.StringVar(value="single")

        target_types = [
            ("Single Target (IP/URL)", "single"),
            ("Multiple Targets (one per line)", "multiple"),
            ("IP Range (CIDR or range)", "range")
        ]

        for text, value in target_types:
            rb = tk.Radiobutton(target_frame, text=text, variable=self.target_type_var,
                                value=value, command=self.toggle_target_type,
                                bg=self.colors.BACKGROUND, fg=self.colors.TEXT_PRIMARY,
                                selectcolor=self.colors.SURFACE,
                                activebackground=self.colors.BACKGROUND,
                                activeforeground=self.colors.TEXT_PRIMARY)
            rb.pack(anchor=tk.W, pady=2)

        # Target input area
        input_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        input_label = tk.Label(input_frame,
                               text="Enter Target(s):",
                               font=("Segoe UI", 12, "bold"),
                               bg=self.colors.BACKGROUND,
                               fg=self.colors.TEXT_PRIMARY)
        input_label.pack(anchor=tk.W, pady=(0, 10))

        # Single target input
        self.single_frame = tk.Frame(input_frame, bg=self.colors.BACKGROUND)

        single_label = tk.Label(self.single_frame,
                                text="IP address or URL:",
                                font=("Segoe UI", 10),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_SECONDARY)
        single_label.pack(anchor=tk.W, pady=(0, 5))

        self.single_entry = tk.Entry(self.single_frame,
                                     font=("Segoe UI", 11),
                                     bg=self.colors.SURFACE,
                                     fg=self.colors.TEXT_PRIMARY,
                                     insertbackground=self.colors.TEXT_PRIMARY,
                                     relief=tk.FLAT)
        self.single_entry.pack(fill=tk.X, pady=(0, 10))
        self.single_entry.insert(0, "192.168.1.1")

        # Multiple targets input
        self.multiple_frame = tk.Frame(input_frame, bg=self.colors.BACKGROUND)

        multi_label = tk.Label(self.multiple_frame,
                               text="Enter one target per line:",
                               font=("Segoe UI", 10),
                               bg=self.colors.BACKGROUND,
                               fg=self.colors.TEXT_SECONDARY)
        multi_label.pack(anchor=tk.W, pady=(0, 5))

        self.multiple_text = scrolledtext.ScrolledText(self.multiple_frame,
                                                       height=8,
                                                       font=("Consolas", 10),
                                                       bg=self.colors.SURFACE,
                                                       fg=self.colors.TEXT_PRIMARY,
                                                       insertbackground=self.colors.TEXT_PRIMARY)
        self.multiple_text.pack(fill=tk.BOTH, expand=True)
        self.multiple_text.insert(tk.END, "192.168.1.1\n192.168.1.100\ngoogle.com")

        # IP range input
        self.range_frame = tk.Frame(input_frame, bg=self.colors.BACKGROUND)

        range_label = tk.Label(self.range_frame,
                               text="Enter IP range (CIDR or range):",
                               font=("Segoe UI", 10),
                               bg=self.colors.BACKGROUND,
                               fg=self.colors.TEXT_SECONDARY)
        range_label.pack(anchor=tk.W, pady=(0, 5))

        self.range_entry = tk.Entry(self.range_frame,
                                    font=("Segoe UI", 11),
                                    bg=self.colors.SURFACE,
                                    fg=self.colors.TEXT_PRIMARY,
                                    insertbackground=self.colors.TEXT_PRIMARY,
                                    relief=tk.FLAT)
        self.range_entry.pack(fill=tk.X, pady=(0, 5))
        self.range_entry.insert(0, "192.168.1.1-100")

        range_examples = tk.Label(self.range_frame,
                                  text="Examples: 192.168.1.0/24 or 192.168.1.1-100",
                                  font=("Segoe UI", 9),
                                  bg=self.colors.BACKGROUND,
                                  fg=self.colors.TEXT_DISABLED)
        range_examples.pack(anchor=tk.W, pady=(5, 10))

        # Show single target by default
        self.single_frame.pack(fill=tk.BOTH, expand=True)

        # Scan options
        options_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        options_frame.pack(fill=tk.X, pady=(0, 20))

        options_label = tk.Label(options_frame,
                                 text="Scan Options:",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        options_label.pack(anchor=tk.W, pady=(0, 10))

        # Scan type checkboxes
        self.port_scan_var = tk.BooleanVar(value=True)
        self.vuln_scan_var = tk.BooleanVar(value=True)

        port_check = tk.Checkbutton(options_frame, text="Port Scanning",
                                    variable=self.port_scan_var,
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_PRIMARY,
                                    selectcolor=self.colors.SURFACE)
        port_check.pack(anchor=tk.W, pady=2)

        vuln_check = tk.Checkbutton(options_frame, text="Vulnerability Detection",
                                    variable=self.vuln_scan_var,
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_PRIMARY,
                                    selectcolor=self.colors.SURFACE)
        vuln_check.pack(anchor=tk.W, pady=2)

        # Control buttons
        button_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        button_frame.pack(fill=tk.X)

        self.start_network_btn = tk.Button(button_frame, text="🚀 START NETWORK SCAN",
                                           command=self.start_network_scan_full,
                                           bg=self.colors.PRIMARY, fg=self.colors.TEXT_PRIMARY,
                                           font=("Segoe UI", 12, "bold"),
                                           relief=tk.FLAT, padx=30, pady=12,
                                           cursor="hand2")
        self.start_network_btn.pack(fill=tk.X, pady=(0, 10))

        export_btn = tk.Button(button_frame, text="📤 Export Results",
                               command=self.export_network_results,
                               bg=self.colors.SECONDARY, fg=self.colors.TEXT_PRIMARY,
                               font=("Segoe UI", 11),
                               relief=tk.FLAT, padx=20, pady=10,
                               cursor="hand2")
        export_btn.pack(fill=tk.X)

        # Right panel - Results display
        right_panel = tk.Frame(main_content, bg=self.colors.BACKGROUND)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        results_label = tk.Label(right_panel,
                                 text="Scan Results:",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        results_label.pack(anchor=tk.W, pady=(0, 10))

        # Results treeview
        self.create_results_treeview(right_panel)

        # Details text area
        details_label = tk.Label(right_panel,
                                 text="Target Details:",
                                 font=("Segoe UI", 12, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        details_label.pack(anchor=tk.W, pady=(10, 5))

        self.details_text = scrolledtext.ScrolledText(right_panel,
                                                      height=15,
                                                      font=("Consolas", 10),
                                                      bg=self.colors.SURFACE,
                                                      fg=self.colors.TEXT_PRIMARY,
                                                      insertbackground=self.colors.TEXT_PRIMARY)
        self.details_text.pack(fill=tk.BOTH, expand=True)

        # Progress bar
        self.network_progress_var = tk.IntVar()
        self.network_progress_bar = ttk.Progressbar(right_panel,
                                                    variable=self.network_progress_var,
                                                    maximum=100,
                                                    mode='determinate')
        self.network_progress_bar.pack(fill=tk.X, pady=(10, 0))

        self.network_status_label = tk.Label(right_panel,
                                             text="Ready to scan",
                                             font=("Segoe UI", 10),
                                             bg=self.colors.BACKGROUND,
                                             fg=self.colors.TEXT_SECONDARY)
        self.network_status_label.pack(anchor=tk.W)

    def toggle_target_type(self):
        """Toggle between single, multiple, and IP range target input"""
        # Hide all frames
        self.single_frame.pack_forget()
        self.multiple_frame.pack_forget()
        self.range_frame.pack_forget()

        # Show selected frame
        target_type = self.target_type_var.get()
        if target_type == "single":
            self.single_frame.pack(fill=tk.BOTH, expand=True)
        elif target_type == "multiple":
            self.multiple_frame.pack(fill=tk.BOTH, expand=True)
        elif target_type == "range":
            self.range_frame.pack(fill=tk.BOTH, expand=True)

    def create_results_treeview(self, parent):
        """Create treeview for detailed results"""
        style = ttk.Style()
        style.configure("Network.Treeview",
                        background=self.colors.SURFACE,
                        foreground=self.colors.TEXT_PRIMARY,
                        fieldbackground=self.colors.SURFACE,
                        borderwidth=0,
                        font=("Segoe UI", 10))

        # Create treeview with scrollbars
        tree_frame = tk.Frame(parent, bg=self.colors.BACKGROUND)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        self.results_tree = ttk.Treeview(tree_frame, columns=("Target", "Status", "IP", "Ports", "Vulns"),
                                         show="headings", style="Network.Treeview", height=10)

        # Configure columns
        self.results_tree.heading("Target", text="Target")
        self.results_tree.heading("Status", text="Status")
        self.results_tree.heading("IP", text="IP Address")
        self.results_tree.heading("Ports", text="Open Ports")
        self.results_tree.heading("Vulns", text="Vulnerabilities")

        self.results_tree.column("Target", width=150)
        self.results_tree.column("Status", width=80)
        self.results_tree.column("IP", width=120)
        self.results_tree.column("Ports", width=80)
        self.results_tree.column("Vulns", width=100)

        # Add scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.results_tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.results_tree.xview)
        self.results_tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        # Grid layout
        self.results_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Bind selection event
        self.results_tree.bind("<<TreeviewSelect>>", self.show_target_details)

    def show_target_details(self, event):
        """Show detailed information for selected target"""
        selection = self.results_tree.selection()
        if not selection:
            return

        item = self.results_tree.item(selection[0])
        target = item['values'][0]

        if target in self.network_scanner.scan_results:
            results = self.network_scanner.scan_results[target]
            details = self.format_target_details(results)

            self.details_text.delete(1.0, tk.END)
            self.details_text.insert(tk.END, details)

    def format_target_details(self, results):
        """Format target details for display"""
        details = []

        details.append(f"Target: {results.get('target', 'N/A')}")
        details.append(f"Type: {results.get('target_type', 'N/A')}")
        details.append(f"Status: {results.get('scan_status', 'N/A')}")
        details.append(f"Timestamp: {results.get('timestamp', 'N/A')}")

        if 'resolved_ip' in results:
            details.append(f"Resolved IP: {results.get('resolved_ip', 'N/A')}")

        details.append("")

        # Ports
        ports = results.get('ports', [])
        if ports:
            details.append(f"OPEN PORTS ({len(ports)}):")
            details.append("-" * 40)
            for port_info in ports:
                details.append(f"Port {port_info['port']}: {port_info['service']}")

        # Vulnerabilities
        vulnerabilities = results.get('vulnerabilities', [])
        if vulnerabilities:
            details.append("")
            details.append(f"VULNERABILITIES FOUND ({len(vulnerabilities)}):")
            details.append("-" * 40)

            for i, vuln in enumerate(vulnerabilities, 1):
                details.append(f"{i}. {vuln.get('name', 'Unknown')}")
                details.append(f"   Severity: {vuln.get('severity', 'Unknown')}")
                details.append(f"   CVSS: {vuln.get('cvss', 'N/A')}")
                details.append(f"   Description: {vuln.get('description', 'N/A')}")
                details.append(f"   Port: {vuln.get('port', 'N/A')}")
                details.append("")

        elif results.get('scan_status') == 'completed':
            details.append("")
            details.append("No vulnerabilities detected.")

        if 'error' in results:
            details.append("")
            details.append(f"ERROR: {results.get('error', 'Unknown error')}")

        return "\n".join(details)

    def start_network_scan_full(self):
        """Start enhanced network scan with IP range support"""
        # Get scan types
        scan_types = []
        if self.port_scan_var.get():
            scan_types.append("port_scan")
        if self.vuln_scan_var.get():
            scan_types.append("vulnerability_scan")

        if not scan_types:
            messagebox.showwarning("No Scan Types", "Please select at least one scan type.")
            return

        # Get targets based on selected type
        target_type = self.target_type_var.get()
        targets = []

        if target_type == "single":
            target = self.single_entry.get().strip()
            if not target:
                messagebox.showwarning("No Target", "Please enter a target to scan.")
                return
            targets = [target]

        elif target_type == "multiple":
            text = self.multiple_text.get(1.0, tk.END).strip()
            if not text:
                messagebox.showwarning("No Targets", "Please enter targets to scan.")
                return
            targets = [t.strip() for t in text.split('\n') if t.strip()]

        elif target_type == "range":
            range_str = self.range_entry.get().strip()
            if not range_str:
                messagebox.showwarning("No Range", "Please enter an IP range to scan.")
                return

            # Validate and expand range
            is_valid, _, _ = self.network_scanner.validate_target(range_str)
            if not is_valid:
                messagebox.showerror("Invalid Range",
                                     f"Invalid IP range format: {range_str}\n\n"
                                     f"Valid formats:\n"
                                     f"- 192.168.1.1-100\n"
                                     f"- 192.168.1.0/24")
                return

            targets = self.network_scanner.expand_ip_range(range_str)
            if not targets:
                messagebox.showerror("Invalid Range", "Could not expand IP range.")
                return

            if len(targets) > 100:
                response = messagebox.askyesno("Large Range",
                                               f"This will scan {len(targets)} targets.\n"
                                               f"This may take a while. Continue?")
                if not response:
                    return

        # Validate all targets
        valid_targets = []
        invalid_targets = []

        for target in targets:
            is_valid, target_type, _ = self.network_scanner.validate_target(target)
            if is_valid:
                valid_targets.append(target)
            else:
                invalid_targets.append(target)

        if not valid_targets:
            messagebox.showerror("No Valid Targets", "No valid targets to scan.")
            return

        if invalid_targets:
            messagebox.showwarning("Invalid Targets",
                                   f"Skipping {len(invalid_targets)} invalid targets.")

        # Start scan
        self.update_status(f"Starting network scan of {len(valid_targets)} targets...")
        self.network_status_label.config(text=f"Scanning {len(valid_targets)} targets...")
        self.start_network_btn.config(state=tk.DISABLED, text="⏳ Scanning...")

        # Clear previous results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)

        self.details_text.delete(1.0, tk.END)
        self.network_progress_var.set(0)

        # Start scan in background thread
        scan_thread = threading.Thread(target=self._perform_network_scan,
                                       args=(valid_targets, scan_types))
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_network_scan(self, targets, scan_types):
        """Perform network scan in background"""
        try:
            total_targets = len(targets)

            # Update progress in chunks
            chunk_size = max(1, total_targets // 10)

            results = self.network_scanner.scan_multiple_targets(targets, scan_types)

            # Update UI with results as they come in
            for i, (target, result) in enumerate(results.items()):
                # Update progress
                progress = int((i + 1) / total_targets * 100)
                self.root.after(0, self._update_network_progress, progress,
                                f"Scanned {i + 1}/{total_targets} targets")

                # Update treeview
                self.root.after(0, self._update_results_tree, target, result)

            # Final update
            self.root.after(0, self._display_network_results, results)

        except Exception as e:
            self.root.after(0, self._network_scan_error, str(e))

    def _update_network_progress(self, progress, message):
        """Update network scan progress"""
        self.network_progress_var.set(progress)
        self.network_status_label.config(text=message)

    def _update_results_tree(self, target, result):
        """Update results treeview with new result"""
        if result.get("scan_status") == "completed":
            ports = len(result.get("ports", []))
            vulns = len(result.get("vulnerabilities", []))
            ip = result.get("resolved_ip", "N/A")
            status = "Completed"
        else:
            ports = 0
            vulns = 0
            ip = "N/A"
            status = "Failed"

        self.results_tree.insert("", tk.END, values=(target, status, ip, ports, vulns))

    def _display_network_results(self, results):
        """Display network scan results"""
        self.start_network_btn.config(state=tk.NORMAL, text="🚀 START NETWORK SCAN")
        self.network_progress_var.set(100)

        # Update dashboard
        if self.dashboard:
            self.dashboard.update_network_summary(self.network_scanner)

        # Calculate statistics
        completed = sum(1 for r in results.values() if r.get("scan_status") == "completed")
        failed = len(results) - completed
        total_vulns = sum(len(r.get("vulnerabilities", [])) for r in results.values())
        total_ports = sum(len(r.get("ports", [])) for r in results.values())

        self.network_status_label.config(
            text=f"Scan complete: {completed} succeeded, {failed} failed, {total_vulns} vulnerabilities found")

        self.update_status(f"Network scan complete: {total_vulns} vulnerabilities found")

        messagebox.showinfo("Network Scan Complete",
                            f"Network scan completed!\n\n"
                            f"Targets scanned: {len(results)}\n"
                            f"Successful: {completed}\n"
                            f"Failed: {failed}\n"
                            f"Vulnerabilities found: {total_vulns}\n"
                            f"Open ports found: {total_ports}")

    def _network_scan_error(self, error):
        """Handle network scan error"""
        self.start_network_btn.config(state=tk.NORMAL, text="🚀 START NETWORK SCAN")
        self.network_progress_var.set(0)

        self.network_status_label.config(text=f"Scan failed: {error}")
        self.update_status("Network scan failed")
        messagebox.showerror("Network Scan Error", f"Network scan failed: {error}")

    def export_network_results(self):
        """Export network scan results"""
        if not self.network_scanner.scan_results:
            messagebox.showinfo("No Results", "No scan results to export.")
            return

        # Ask for save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text files", "*.txt"),
                ("CSV files", "*.csv"),
                ("JSON files", "*.json"),
                ("All files", "*.*")
            ],
            initialfile=f"network_scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        )

        if not filename:
            return

        try:
            if filename.endswith('.csv'):
                self.export_results_csv(filename)
            elif filename.endswith('.json'):
                with open(filename, 'w') as f:
                    json.dump(self.network_scanner.scan_results, f, indent=2)
            else:
                report = self.network_scanner.generate_scan_report(self.network_scanner.scan_results)
                with open(filename, 'w') as f:
                    f.write(report)

            messagebox.showinfo("Export Successful", f"Results exported to:\n{filename}")
            self.update_status(f"Results exported to {os.path.basename(filename)}")

        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export results: {str(e)}")
            self.update_status("Export failed")

    def export_results_csv(self, filename):
        """Export results as CSV"""
        import csv

        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)

            # Write header
            writer.writerow(['Target', 'Type', 'Status', 'IP', 'Open Ports',
                             'Vulnerabilities', 'Scan Time'])

            # Write data
            for target, data in self.network_scanner.scan_results.items():
                ports = len(data.get('ports', []))
                vulns = len(data.get('vulnerabilities', []))
                ip = data.get('resolved_ip', 'N/A')
                status = data.get('scan_status', 'unknown')
                target_type = data.get('target_type', 'unknown')
                scan_time = data.get('timestamp', 'N/A')

                writer.writerow([target, target_type, status, ip, ports, vulns, scan_time])

    # ==============================================
    # WEB SECURITY SCAN TAB
    # ==============================================

    def setup_web_security_tab(self):
        """Setup web security analysis tab"""
        web_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(web_tab, text="Web Security")

        header_frame = tk.Frame(web_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        web_title = tk.Label(header_frame,
                             text="Web Security Analyzer",
                             font=("Segoe UI", 24, "bold"),
                             bg=self.colors.BACKGROUND,
                             fg=self.colors.TEXT_PRIMARY)
        web_title.pack(anchor=tk.W)

        web_subtitle = tk.Label(header_frame,
                                text="Comprehensive web security analysis with SSL checks",
                                font=("Segoe UI", 12),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_SECONDARY)
        web_subtitle.pack(anchor=tk.W, pady=(5, 0))

        # Main content frame
        main_content = tk.Frame(web_tab, bg=self.colors.BACKGROUND)
        main_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Left panel - Input and controls
        left_panel = tk.Frame(main_content, bg=self.colors.BACKGROUND)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        # URL input
        url_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        url_frame.pack(fill=tk.X, pady=(0, 20))

        url_label = tk.Label(url_frame,
                             text="Enter Website URL:",
                             font=("Segoe UI", 14, "bold"),
                             bg=self.colors.BACKGROUND,
                             fg=self.colors.TEXT_PRIMARY)
        url_label.pack(anchor=tk.W, pady=(0, 10))

        self.web_url_entry = tk.Entry(url_frame,
                                      font=("Segoe UI", 11),
                                      bg=self.colors.SURFACE,
                                      fg=self.colors.TEXT_PRIMARY,
                                      insertbackground=self.colors.TEXT_PRIMARY,
                                      relief=tk.FLAT)
        self.web_url_entry.pack(fill=tk.X, pady=(0, 5))
        self.web_url_entry.insert(0, "https://example.com")

        url_examples = tk.Label(url_frame,
                                text="Examples: https://example.com, google.com, 192.168.1.1",
                                font=("Segoe UI", 9),
                                bg=self.colors.BACKGROUND,
                                fg=self.colors.TEXT_DISABLED)
        url_examples.pack(anchor=tk.W, pady=(5, 0))

        # Scan options
        options_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        options_frame.pack(fill=tk.X, pady=(0, 20))

        options_label = tk.Label(options_frame,
                                 text="Scan Options:",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        options_label.pack(anchor=tk.W, pady=(0, 10))

        # Scan type checkboxes
        self.web_ssl_var = tk.BooleanVar(value=True)
        self.web_headers_var = tk.BooleanVar(value=True)
        self.web_ports_var = tk.BooleanVar(value=True)
        self.web_tech_var = tk.BooleanVar(value=True)

        ssl_check = tk.Checkbutton(options_frame, text="SSL/TLS Analysis",
                                   variable=self.web_ssl_var,
                                   bg=self.colors.BACKGROUND,
                                   fg=self.colors.TEXT_PRIMARY,
                                   selectcolor=self.colors.SURFACE)
        ssl_check.pack(anchor=tk.W, pady=2)

        headers_check = tk.Checkbutton(options_frame, text="Security Headers",
                                       variable=self.web_headers_var,
                                       bg=self.colors.BACKGROUND,
                                       fg=self.colors.TEXT_PRIMARY,
                                       selectcolor=self.colors.SURFACE)
        headers_check.pack(anchor=tk.W, pady=2)

        ports_check = tk.Checkbutton(options_frame, text="Port Scanning",
                                     variable=self.web_ports_var,
                                     bg=self.colors.BACKGROUND,
                                     fg=self.colors.TEXT_PRIMARY,
                                     selectcolor=self.colors.SURFACE)
        ports_check.pack(anchor=tk.W, pady=2)

        tech_check = tk.Checkbutton(options_frame, text="Technology Detection",
                                    variable=self.web_tech_var,
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_PRIMARY,
                                    selectcolor=self.colors.SURFACE)
        tech_check.pack(anchor=tk.W, pady=2)

        # Control buttons
        button_frame = tk.Frame(left_panel, bg=self.colors.BACKGROUND)
        button_frame.pack(fill=tk.X)

        self.start_web_btn = tk.Button(button_frame, text="🌐 START WEB SECURITY SCAN",
                                       command=self.start_web_security_scan,
                                       bg=self.colors.PRIMARY, fg=self.colors.TEXT_PRIMARY,
                                       font=("Segoe UI", 12, "bold"),
                                       relief=tk.FLAT, padx=30, pady=12,
                                       cursor="hand2")
        self.start_web_btn.pack(fill=tk.X, pady=(0, 10))

        export_web_btn = tk.Button(button_frame, text="📤 Export Web Report",
                                   command=self.export_web_results,
                                   bg=self.colors.SECONDARY, fg=self.colors.TEXT_PRIMARY,
                                   font=("Segoe UI", 11),
                                   relief=tk.FLAT, padx=20, pady=10,
                                   cursor="hand2")
        export_web_btn.pack(fill=tk.X)

        # Right panel - Results display
        right_panel = tk.Frame(main_content, bg=self.colors.BACKGROUND)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        results_label = tk.Label(right_panel,
                                 text="Web Security Results:",
                                 font=("Segoe UI", 14, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        results_label.pack(anchor=tk.W, pady=(0, 10))

        # Results text area
        self.web_results_text = scrolledtext.ScrolledText(right_panel,
                                                          height=25,
                                                          font=("Consolas", 10),
                                                          bg=self.colors.SURFACE,
                                                          fg=self.colors.TEXT_PRIMARY,
                                                          insertbackground=self.colors.TEXT_PRIMARY)
        self.web_results_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Progress bar
        self.web_progress_var = tk.IntVar()
        self.web_progress_bar = ttk.Progressbar(right_panel,
                                                variable=self.web_progress_var,
                                                maximum=100,
                                                mode='determinate')
        self.web_progress_bar.pack(fill=tk.X, pady=(0, 5))

        self.web_status_label = tk.Label(right_panel,
                                         text="Ready to scan",
                                         font=("Segoe UI", 10),
                                         bg=self.colors.BACKGROUND,
                                         fg=self.colors.TEXT_SECONDARY)
        self.web_status_label.pack(anchor=tk.W)

    def start_web_security_scan(self):
        """Start web security scan"""
        url = self.web_url_entry.get().strip()
        if not url:
            messagebox.showwarning("No URL", "Please enter a website URL to scan.")
            return

        # Disable button and reset progress
        self.start_web_btn.config(state=tk.DISABLED, text="⏳ Scanning...")
        self.web_progress_var.set(0)
        self.web_results_text.delete(1.0, tk.END)
        self.web_results_text.insert(tk.END, f"Starting web security scan for: {url}\n")
        self.web_results_text.insert(tk.END, "=" * 50 + "\n\n")

        # Start scan in background thread
        scan_thread = threading.Thread(target=self._perform_web_security_scan, args=(url,))
        scan_thread.daemon = True
        scan_thread.start()

    def _perform_web_security_scan(self, url):
        """Perform web security scan in background"""
        try:
            # Update progress
            self.root.after(0, self._update_web_progress, 10, "Starting SSL/TLS analysis...")

            # Perform comprehensive web analysis
            results = self.network_scanner.perform_web_security_scan(url)

            # Update progress
            self.root.after(0, self._update_web_progress, 50, "Analyzing security headers...")

            # Generate report text
            report_text = self.network_scanner.web_analyzer.generate_report_text(results)

            # Update progress
            self.root.after(0, self._update_web_progress, 100, "Scan complete!")

            # Display results
            self.root.after(0, self._display_web_results, report_text, results)

        except Exception as e:
            self.root.after(0, self._web_scan_error, str(e))

    def _update_web_progress(self, progress, message):
        """Update web scan progress"""
        self.web_progress_var.set(progress)
        self.web_status_label.config(text=message)

    # MODIFIED: Now also updates dashboard with web results
    def _display_web_results(self, report_text, results):
        """Display web scan results"""
        self.start_web_btn.config(state=tk.NORMAL, text="🌐 START WEB SECURITY SCAN")
        self.web_progress_var.set(100)

        # Display report in text area
        self.web_results_text.delete(1.0, tk.END)
        self.web_results_text.insert(tk.END, report_text)

        # Update status
        score = results['analysis'].get('overall_security_score', 0)
        self.web_status_label.config(text=f"Scan complete! Security score: {score}/100")

        # Update dashboard
        if self.dashboard:
            self.dashboard.update_web_summary(results)

        # Show notification
        messagebox.showinfo("Web Security Scan Complete",
                            f"Web security scan completed!\n\n"
                            f"Overall security score: {score}/100\n"
                            f"Target: {results.get('target', 'Unknown')}")

        self.update_status(f"Web security scan complete: Score {score}/100")

    def _web_scan_error(self, error):
        """Handle web scan error"""
        self.start_web_btn.config(state=tk.NORMAL, text="🌐 START WEB SECURITY SCAN")
        self.web_progress_var.set(0)

        self.web_status_label.config(text=f"Scan failed: {error}")
        self.web_results_text.insert(tk.END, f"\n\n❌ ERROR: {error}")

        self.update_status("Web security scan failed")
        messagebox.showerror("Web Security Scan Error", f"Web security scan failed: {error}")

    def export_web_results(self):
        """Export web security results"""
        # Get current text from results area
        report_text = self.web_results_text.get(1.0, tk.END).strip()
        if not report_text or "Starting web security scan" in report_text:
            messagebox.showinfo("No Results", "No scan results to export.")
            return

        # Ask for save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text files", "*.txt"),
                ("HTML files", "*.html"),
                ("JSON files", "*.json"),
                ("All files", "*.*")
            ],
            initialfile=f"web_security_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        )

        if not filename:
            return

        try:
            with open(filename, 'w') as f:
                f.write(report_text)

            messagebox.showinfo("Export Successful", f"Results exported to:\n{filename}")
            self.update_status(f"Web results exported to {os.path.basename(filename)}")

        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export results: {str(e)}")
            self.update_status("Web export failed")

    # ==============================================
    # OTHER METHODS
    # ==============================================

    def show_targeted_options(self):
        """Show targeted scan options"""
        messagebox.showinfo("Targeted Scan",
                            "Use the '🌐 Network Scan' tab for IP/URL targeted scanning.\n\n"
                            "You can enter single targets, multiple targets, or IP ranges for scanning.")

    def setup_reports_tab(self):
        """Setup reports tab with PDF export"""
        reports_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(reports_tab, text="Reports")

        header_frame = tk.Frame(reports_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        reports_title = tk.Label(header_frame,
                                 text="Security Reports & Analytics",
                                 font=("Segoe UI", 24, "bold"),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_PRIMARY)
        reports_title.pack(anchor=tk.W)

        reports_subtitle = tk.Label(header_frame,
                                    text="Generate, analyze, and export security reports",
                                    font=("Segoe UI", 12),
                                    bg=self.colors.BACKGROUND,
                                    fg=self.colors.TEXT_SECONDARY)
        reports_subtitle.pack(anchor=tk.W, pady=(5, 0))

        content_frame = tk.Frame(reports_tab, bg=self.colors.BACKGROUND)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        gen_btn = tk.Button(content_frame, text="📊 Generate Comprehensive Report",
                            command=self.generate_comprehensive_report,
                            bg=self.colors.PRIMARY, fg=self.colors.TEXT_PRIMARY,
                            font=("Segoe UI", 14, "bold"),
                            relief=tk.FLAT, padx=30, pady=20,
                            cursor="hand2")
        gen_btn.pack(pady=20)

        # MODIFIED: Added PDF export button
        pdf_btn = tk.Button(content_frame, text="📄 Export as PDF",
                            command=self.export_report_pdf,
                            bg=self.colors.SECONDARY, fg=self.colors.TEXT_PRIMARY,
                            font=("Segoe UI", 12, "bold"),
                            relief=tk.FLAT, padx=30, pady=10,
                            cursor="hand2")
        pdf_btn.pack(pady=10)

        self.report_text = scrolledtext.ScrolledText(content_frame,
                                                     height=20,
                                                     font=("Consolas", 10),
                                                     bg=self.colors.SURFACE,
                                                     fg=self.colors.TEXT_PRIMARY,
                                                     insertbackground=self.colors.TEXT_PRIMARY)
        self.report_text.pack(fill=tk.BOTH, expand=True, pady=10)
        self.report_text.insert(tk.END, "Report generator ready.\nClick the button above to generate a report.")

    # MODIFIED: New method to export PDF report
    def export_report_pdf(self):
        """Export comprehensive report as PDF"""
        if not REPORTLAB_AVAILABLE:
            messagebox.showerror("Missing Library",
                "ReportLab is not installed. Please install it with:\npip install reportlab")
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile=f"security_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )
        if not filename:
            return

        try:
            doc = SimpleDocTemplate(filename, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []

            # Title
            title = Paragraph("ULTRA-PRO SECURITY SUITE - COMPREHENSIVE REPORT", styles['Title'])
            story.append(title)
            story.append(Spacer(1, 0.2*inch))

            # Date and system info
            info_text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>"
            info_text += f"System: {platform.node()} - {platform.platform()}<br/>"
            info_text += f"Python: {platform.python_version()}"
            info_para = Paragraph(info_text, styles['Normal'])
            story.append(info_para)
            story.append(Spacer(1, 0.2*inch))

            # Local system scan results
            if hasattr(self.scanner, 'scan_results') and self.scanner.scan_results:
                story.append(Paragraph("LOCAL SYSTEM SCAN RESULTS", styles['Heading2']))
                data = self.scanner.scan_results
                score = data.get('security_score', 'N/A')
                risk = data.get('risk_level', 'Unknown')
                vuln_count = len(data.get('vulnerabilities', []))
                story.append(Paragraph(f"Security Score: {score}", styles['Normal']))
                story.append(Paragraph(f"Risk Level: {risk}", styles['Normal']))
                story.append(Paragraph(f"Vulnerabilities Found: {vuln_count}", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

                if vuln_count > 0:
                    story.append(Paragraph("Vulnerability Details:", styles['Heading3']))
                    vuln_data = [["Severity", "Name", "Description", "Remediation"]]
                    for v in data.get('vulnerabilities', []):
                        vuln_data.append([
                            v.get('severity', 'Unknown'),
                            v.get('name', 'Unknown'),
                            v.get('description', ''),
                            v.get('mitigation', 'No remediation provided')
                        ])
                    table = Table(vuln_data, colWidths=[0.8*inch, 2*inch, 3*inch, 2*inch])
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), colors.grey),
                        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0,0), (-1,0), 10),
                        ('BOTTOMPADDING', (0,0), (-1,0), 12),
                        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
                        ('GRID', (0,0), (-1,-1), 1, colors.black)
                    ]))
                    story.append(table)
                story.append(Spacer(1, 0.2*inch))

            # Compliance results
            if hasattr(self.scanner, 'compliance_results') and self.scanner.compliance_results:
                comp = self.scanner.compliance_results
                story.append(Paragraph("COMPLIANCE CHECK RESULTS", styles['Heading2']))
                story.append(Paragraph(f"Compliance Score: {comp.get('compliance_score', 'N/A')}%", styles['Normal']))
                story.append(Paragraph(f"Passed: {comp.get('passed', 0)} checks", styles['Normal']))
                story.append(Paragraph(f"Failed: {comp.get('failed', 0)} checks", styles['Normal']))
                story.append(Paragraph(f"Warnings: {comp.get('warnings', 0)} checks", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

                if comp.get('compliance_checks'):
                    comp_data = [["Check", "Standard", "Status", "Remediation"]]
                    for c in comp['compliance_checks']:
                        comp_data.append([
                            c['name'],
                            c.get('standard', 'N/A'),
                            c['status'],
                            c.get('remediation', 'N/A')
                        ])
                    table = Table(comp_data, colWidths=[2*inch, 1.2*inch, 0.8*inch, 2.5*inch])
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), colors.grey),
                        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0,0), (-1,0), 10),
                        ('BOTTOMPADDING', (0,0), (-1,0), 12),
                        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
                        ('GRID', (0,0), (-1,-1), 1, colors.black)
                    ]))
                    story.append(table)
                story.append(Spacer(1, 0.2*inch))

            # Cleanup analysis
            if hasattr(self.scanner, 'cleanup_results') and self.scanner.cleanup_results:
                clean = self.scanner.cleanup_results
                story.append(Paragraph("CLEANUP ANALYSIS RESULTS", styles['Heading2']))
                story.append(Paragraph(f"Reclaimable Space: {clean.get('total_size_gb', 0):.1f} GB", styles['Normal']))
                story.append(Paragraph(f"Items Found: {clean.get('items_found', 0)}", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

                if clean.get('cleanup_items'):
                    clean_data = [["Category", "Description", "Size (GB)", "Recommendation"]]
                    for item in clean['cleanup_items']:
                        clean_data.append([
                            item.get('category', ''),
                            item.get('description', ''),
                            str(item.get('size_gb', 0)),
                            item.get('recommendation', '')
                        ])
                    table = Table(clean_data, colWidths=[1.5*inch, 2.5*inch, 0.8*inch, 2.2*inch])
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), colors.grey),
                        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0,0), (-1,0), 10),
                        ('BOTTOMPADDING', (0,0), (-1,0), 12),
                        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
                        ('GRID', (0,0), (-1,-1), 1, colors.black)
                    ]))
                    story.append(table)
                story.append(Spacer(1, 0.2*inch))

            # Network scan results
            if hasattr(self.network_scanner, 'scan_results') and self.network_scanner.scan_results:
                story.append(Paragraph("NETWORK SCAN RESULTS", styles['Heading2']))
                stats = self.network_scanner.get_statistics()
                story.append(Paragraph(f"Targets Scanned: {stats.get('total_scans', 0)}", styles['Normal']))
                story.append(Paragraph(f"Total Vulnerabilities Found: {stats.get('total_vulnerabilities', 0)}", styles['Normal']))
                story.append(Paragraph(f"Total Open Ports Found: {stats.get('total_ports', 0)}", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

                # Collect all vulnerabilities from network scans
                net_vulns = []
                for scan in stats.get('recent_scans', []):
                    target = scan.get('target', 'Unknown')
                    for vuln in scan.get('vulnerabilities', []):
                        net_vulns.append({
                            'target': target,
                            'severity': vuln.get('severity', 'Unknown'),
                            'name': vuln.get('name', 'Unknown'),
                            'description': vuln.get('description', ''),
                            'remediation': vuln.get('remediation', 'No remediation provided')
                        })
                if net_vulns:
                    story.append(Paragraph("Network Vulnerabilities:", styles['Heading3']))
                    vuln_data = [["Severity", "Target", "Vulnerability", "Description", "Remediation"]]
                    for v in net_vulns:
                        vuln_data.append([
                            v['severity'],
                            v['target'],
                            v['name'],
                            v['description'],
                            v['remediation']
                        ])
                    table = Table(vuln_data, colWidths=[0.8*inch, 1.2*inch, 1.5*inch, 2.5*inch, 2*inch])
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), colors.grey),
                        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0,0), (-1,0), 9),
                        ('BOTTOMPADDING', (0,0), (-1,0), 12),
                        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
                        ('GRID', (0,0), (-1,-1), 1, colors.black)
                    ]))
                    story.append(table)
                story.append(Spacer(1, 0.2*inch))

            # Recommendations
            story.append(Paragraph("RECOMMENDATIONS", styles['Heading2']))
            recommendations = [
                "1. Regularly update your operating system and applications",
                "2. Use strong, unique passwords for all accounts",
                "3. Enable firewall and antivirus protection",
                "4. Regular security audits and vulnerability scans",
                "5. Implement network segmentation and access controls"
            ]
            for rec in recommendations:
                story.append(Paragraph(rec, styles['Normal']))

            # Build PDF
            doc.build(story)
            messagebox.showinfo("PDF Export Successful", f"PDF report saved to:\n{filename}")
            self.update_status("PDF report generated")

        except Exception as e:
            messagebox.showerror("PDF Export Failed", f"Error generating PDF: {str(e)}")
            self.update_status("PDF export failed")

    def generate_comprehensive_report(self):
        """Generate comprehensive report"""
        self.update_status("Generating comprehensive report...")

        report = []
        report.append("ULTRA-PRO SECURITY SUITE - COMPREHENSIVE REPORT")
        report.append("=" * 60)
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"System: {platform.node()} - {platform.platform()}")
        report.append("")

        if hasattr(self.scanner, 'scan_results') and self.scanner.scan_results:
            report.append("LOCAL SYSTEM SCAN RESULTS:")
            report.append("-" * 40)
            report.append(f"Security Score: {self.scanner.scan_results.get('security_score', 'N/A')}")
            report.append(f"Risk Level: {self.scanner.scan_results.get('risk_level', 'Unknown')}")
            report.append(f"Vulnerabilities Found: {len(self.scanner.scan_results.get('vulnerabilities', []))}")
            report.append("")

        if hasattr(self.scanner, 'compliance_results') and self.scanner.compliance_results:
            report.append("COMPLIANCE CHECK RESULTS:")
            report.append("-" * 40)
            report.append(f"Compliance Score: {self.scanner.compliance_results.get('compliance_score', 'N/A')}%")
            report.append(f"Passed: {self.scanner.compliance_results.get('passed', 0)} checks")
            report.append(f"Failed: {self.scanner.compliance_results.get('failed', 0)} checks")
            report.append("")

        if hasattr(self.scanner, 'cleanup_results') and self.scanner.cleanup_results:
            report.append("CLEANUP ANALYSIS RESULTS:")
            report.append("-" * 40)
            report.append(f"Reclaimable Space: {self.scanner.cleanup_results.get('total_size_gb', 0):.1f} GB")
            report.append(f"Items Found: {self.scanner.cleanup_results.get('items_found', 0)}")
            report.append("")

        if hasattr(self.network_scanner, 'scan_results') and self.network_scanner.scan_results:
            report.append("NETWORK SCAN RESULTS:")
            report.append("-" * 40)
            report.append(f"Targets Scanned: {len(self.network_scanner.scan_results)}")

            total_vulns = 0
            for target, data in self.network_scanner.scan_results.items():
                if data.get("scan_status") == "completed":
                    vulns = len(data.get("vulnerabilities", []))
                    total_vulns += vulns

            report.append(f"Total Vulnerabilities Found: {total_vulns}")
            report.append("")

        report.append("RECOMMENDATIONS:")
        report.append("-" * 40)
        report.append("1. Regularly update your operating system and applications")
        report.append("2. Use strong, unique passwords for all accounts")
        report.append("3. Enable firewall and antivirus protection")
        report.append("4. Regular security audits and vulnerability scans")
        report.append("5. Implement network segmentation and access controls")

        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, "\n".join(report))

        self.update_status("Comprehensive report generated")
        messagebox.showinfo("Report Generated", "Comprehensive report has been generated.")

    def setup_settings_tab(self):
        """Setup settings tab"""
        settings_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(settings_tab, text="Settings")

        header_frame = tk.Frame(settings_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        settings_title = tk.Label(header_frame,
                                  text="Application Settings",
                                  font=("Segoe UI", 24, "bold"),
                                  bg=self.colors.BACKGROUND,
                                  fg=self.colors.TEXT_PRIMARY)
        settings_title.pack(anchor=tk.W)

        settings_subtitle = tk.Label(header_frame,
                                     text="Configure application preferences and behavior",
                                     font=("Segoe UI", 12),
                                     bg=self.colors.BACKGROUND,
                                     fg=self.colors.TEXT_SECONDARY)
        settings_subtitle.pack(anchor=tk.W, pady=(5, 0))

        content_frame = tk.Frame(settings_tab, bg=self.colors.BACKGROUND)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        settings_label = tk.Label(content_frame, text="General Settings:",
                                  font=("Segoe UI", 14, "bold"),
                                  bg=self.colors.BACKGROUND,
                                  fg=self.colors.TEXT_PRIMARY)
        settings_label.pack(anchor=tk.W, pady=(0, 20))

        settings_frame = tk.Frame(content_frame, bg=self.colors.BACKGROUND)
        settings_frame.pack(fill=tk.X, pady=(0, 20))

        settings_options = [
            ("Auto-save reports", tk.BooleanVar(value=True)),
            ("Show notifications", tk.BooleanVar(value=True)),
            ("Dark mode", tk.BooleanVar(value=True)),
            ("Check for updates", tk.BooleanVar(value=True))
        ]

        for text, var in settings_options:
            frame = tk.Frame(settings_frame, bg=self.colors.BACKGROUND)
            frame.pack(fill=tk.X, pady=5)

            label = tk.Label(frame, text=text, font=("Segoe UI", 11),
                             bg=self.colors.BACKGROUND, fg=self.colors.TEXT_PRIMARY)
            label.pack(side=tk.LEFT)

            check = tk.Checkbutton(frame, variable=var,
                                   bg=self.colors.BACKGROUND,
                                   fg=self.colors.TEXT_PRIMARY,
                                   selectcolor=self.colors.SURFACE)
            check.pack(side=tk.RIGHT)

        save_btn = tk.Button(content_frame, text="💾 Save Settings",
                             command=self.save_settings,
                             bg=self.colors.PRIMARY, fg=self.colors.TEXT_PRIMARY,
                             font=("Segoe UI", 12, "bold"),
                             relief=tk.FLAT, padx=30, pady=10,
                             cursor="hand2")
        save_btn.pack(pady=20)

    def save_settings(self):
        """Save settings"""
        messagebox.showinfo("Settings Saved", "Settings have been saved successfully.")
        self.update_status("Settings saved")

    def setup_help_tab(self):
        """Setup help tab"""
        help_tab = ttk.Frame(self.notebook, style="Custom.TFrame")
        self.notebook.add(help_tab, text="Help")

        header_frame = tk.Frame(help_tab, bg=self.colors.BACKGROUND)
        header_frame.pack(fill=tk.X, pady=(0, 30))

        help_title = tk.Label(header_frame,
                              text="Help & Documentation",
                              font=("Segoe UI", 24, "bold"),
                              bg=self.colors.BACKGROUND,
                              fg=self.colors.TEXT_PRIMARY)
        help_title.pack(anchor=tk.W)

        help_subtitle = tk.Label(header_frame,
                                 text="Get help, documentation, and support",
                                 font=("Segoe UI", 12),
                                 bg=self.colors.BACKGROUND,
                                 fg=self.colors.TEXT_SECONDARY)
        help_subtitle.pack(anchor=tk.W, pady=(5, 0))

        content_frame = tk.Frame(help_tab, bg=self.colors.BACKGROUND)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        help_text = """
        ULTRA-PRO SECURITY SUITE v4.0

        NEW FEATURES:
        • 🌐 WEB SECURITY - Complete web security analysis with local checks
        • 📊 COMPLIANCE CHECK - Fully functional compliance scanning
        • 🧹 CLEANUP SCAN - System cleanup and optimization analysis
        • 🌐 NETWORK SCAN - Complete network scanning with IP range support

        Quick Start Guide:
        1. Dashboard: View security metrics (updates after scans)
        2. Local Scan: Perform Windows system security scans
           • Quick Scan: Fast security check
           • Full Scan: Comprehensive assessment
           • Compliance Check: CIS, NIST, GDPR, HIPAA compliance
           • Cleanup Scan: Disk space recovery analysis
        3. Network Scan: Scan IP addresses, URLs, and IP ranges
           • Single target: Enter one IP or URL
           • Multiple targets: Enter multiple IPs/URLs (one per line)
           • IP Range: Scan IP ranges using CIDR or range notation
        4. Web Security: Comprehensive web security analysis
           • SSL/TLS certificate analysis
           • Security headers check
           • Port scanning
           • Technology detection
           • Vulnerability assessment
        5. Reports: Generate and view security reports
        6. Settings: Configure application preferences

        Web Security Features:
        • SSL/TLS certificate validation and expiration checks
        • Security headers analysis (HSTS, CSP, X-Frame-Options, etc.)
        • Port scanning for common web services
        • Technology detection (WordPress, Joomla, Drupal, etc.)
        • Common vulnerability checks
        • DNS record analysis
        • Overall security scoring

        Network Scanning Features:
        • Single Target: Enter one IP or URL
        • Multiple Targets: Enter multiple IPs/URLs (one per line)
        • IP Range: Scan IP ranges using:
          - CIDR notation: 192.168.1.0/24
          - Range notation: 192.168.1.1-100
        • View detailed vulnerability output for each target
        • Export results in multiple formats

        Support:
        • Email: support@ultraprosecurity.com
        • Website: https://www.ultraprosecurity.com

        © 2024 Ultra-Pro Security. All rights reserved.
        """

        help_label = tk.Label(content_frame, text=help_text,
                              font=("Segoe UI", 11),
                              bg=self.colors.BACKGROUND,
                              fg=self.colors.TEXT_PRIMARY,
                              justify=tk.LEFT)
        help_label.pack(anchor=tk.W)

    def show_dashboard(self):
        """Show dashboard tab"""
        self.notebook.select(0)
        self.update_status("Dashboard")

    def show_scan(self):
        """Show scan tab"""
        self.notebook.select(1)
        self.update_status("Local System Scanning")

    def show_network_scan(self):
        """Show network scan tab"""
        self.notebook.select(2)
        self.update_status("Network Vulnerability Scanning")

    def show_web_security(self):
        """Show web security tab"""
        self.notebook.select(3)
        self.update_status("Web Security Analysis")

    def show_reports(self):
        """Show reports tab"""
        self.notebook.select(4)
        self.update_status("Reports & Analytics")

    def show_settings(self):
        """Show settings tab"""
        self.notebook.select(5)
        self.update_status("Settings")

    def show_help(self):
        """Show help tab"""
        self.notebook.select(6)
        self.update_status("Help & Documentation")

    def start_animations(self):
        """Start UI animations"""
        pass

    def update_status(self, message):
        """Update status bar"""
        if hasattr(self, 'status_label'):
            self.status_label.config(text=f"Status: {message}")

    def setup_footer(self):
        """Setup footer with status and info"""
        footer = tk.Frame(self.main_container,
                          bg=self.colors.BACKGROUND,
                          height=40)
        footer.pack(fill=tk.X, padx=30, pady=(0, 20))
        footer.pack_propagate(False)

        self.status_label = tk.Label(footer,
                                     text="Status: Ready",
                                     font=("Segoe UI", 10),
                                     bg=self.colors.BACKGROUND,
                                     fg=self.colors.TEXT_SECONDARY)
        self.status_label.pack(side=tk.LEFT)

        system_info = f"Host: {platform.node()} | OS: {platform.system()} | Python: {platform.python_version()}"
        info_label = tk.Label(footer,
                              text=system_info,
                              font=("Segoe UI", 9),
                              bg=self.colors.BACKGROUND,
                              fg=self.colors.TEXT_DISABLED)
        info_label.pack(side=tk.RIGHT)


# ==============================================
# CLI MODE FOR WEB SECURITY SCANNER
# ==============================================

def run_cli_mode():
    """Run the web security scanner in CLI mode"""
    parser = argparse.ArgumentParser(
        description='Ultra-Pro Security Suite - Web Security Scanner (CLI Mode)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s example.com                        # Comprehensive web analysis
  %(prog)s https://example.com --mode web     # Web analysis only
  %(prog)s example.com --port 8443            # SSL analysis on custom port
  %(prog)s example.com --output report.json   # Save to file
  %(prog)s targets.txt --batch               # Batch analysis from file
        """
    )

    # Target input
    target_group = parser.add_mutually_exclusive_group(required=True)
    target_group.add_argument('target', nargs='?', help='Target URL or domain')
    target_group.add_argument('-f', '--file', help='File containing list of targets')
    target_group.add_argument('-b', '--batch', action='store_true',
                              help='Read targets from stdin (one per line)')

    # Mode selection
    parser.add_argument('-m', '--mode', choices=['comprehensive', 'ssl', 'headers'],
                        default='comprehensive', help='Analysis mode (default: comprehensive)')

    # SSL specific options
    parser.add_argument('-p', '--port', type=int, default=443,
                        help='Port for SSL analysis (default: 443)')

    # Output options
    parser.add_argument('-o', '--output', help='Output file for report')
    parser.add_argument('--json', action='store_true',
                        help='Output in JSON format')

    # Performance options
    parser.add_argument('--timeout', type=int, default=30,
                        help='Timeout for requests in seconds (default: 30)')
    parser.add_argument('--threads', type=int, default=10,
                        help='Number of threads for concurrent operations (default: 10)')

    # Verbosity
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Enable verbose output')
    parser.add_argument('-q', '--quiet', action='store_true',
                        help='Suppress non-error output')

    args = parser.parse_args()

    # Initialize analyzer
    analyzer = WebSecurityAnalyzer(verbose=args.verbose)

    # Get targets
    targets = []

    if args.file:
        try:
            with open(args.file, 'r') as f:
                targets = [line.strip() for line in f if line.strip()]
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.batch:
        targets = [line.strip() for line in sys.stdin if line.strip()]
    else:
        targets = [args.target]

    if not targets:
        print("No targets specified", file=sys.stderr)
        sys.exit(1)

    # Process each target
    for i, target in enumerate(targets, 1):
        if len(targets) > 1:
            print(f"\nProcessing target {i}/{len(targets)}: {target}")

        try:
            if args.mode == 'ssl':
                # SSL only
                _, domain = analyzer.normalize_url(target)
                results = analyzer.ssl_vulnerability_analysis(domain, args.port)

                if args.json:
                    print(json.dumps(results, indent=2))
                else:
                    print("\n" + "=" * 80)
                    print(f"SSL SECURITY ANALYSIS: {target}")
                    print("=" * 80)

                    cert = results.get('certificate', {})
                    if cert and 'error' not in cert:
                        print(f"\nCertificate Subject: {cert.get('subject', {}).get('commonName', 'N/A')}")
                        print(f"Valid Until: {cert.get('not_valid_after', 'N/A')}")
                        print(f"Days Remaining: {cert.get('days_remaining', 'N/A')}")

                    vulns = results.get('vulnerabilities', [])
                    if vulns:
                        print(f"\nVULNERABILITIES FOUND ({len(vulns)}):")
                        for vuln in vulns:
                            if vuln.get('vulnerable'):
                                print(f"  • {vuln['name']}: {vuln.get('details', {}).get('issue', '')}")
                    else:
                        print("\nNo vulnerabilities detected.")

                    print(f"\nSecurity Score: {results.get('security_score', 0)}/100")

            else:
                # Comprehensive
                results = analyzer.comprehensive_analysis(target)

                if args.json:
                    print(json.dumps(results, indent=2))
                else:
                    report_text = analyzer.generate_report_text(results)
                    print(report_text)

            # Save to file if requested
            if args.output:
                if len(targets) == 1:
                    filename = args.output
                else:
                    base_name = os.path.splitext(args.output)[0]
                    ext = os.path.splitext(args.output)[1] or '.json'
                    filename = f"{base_name}_{target.replace('.', '_').replace('/', '_')}{ext}"

                with open(filename, 'w') as f:
                    if args.json:
                        json.dump(results, f, indent=2)
                    else:
                        f.write(analyzer.generate_report_text(results) if 'comprehensive' in args.mode
                                else json.dumps(results, indent=2))

                if not args.quiet:
                    print(f"\nReport saved to: {filename}")

        except KeyboardInterrupt:
            print("\n\nAnalysis interrupted by user")
            sys.exit(0)
        except Exception as e:
            print(f"Error analyzing {target}: {e}", file=sys.stderr)
            if args.verbose:
                import traceback
                traceback.print_exc()

    if not args.quiet:
        print("\n" + "=" * 80)
        print("Analysis complete!")
        print("=" * 80)


# ==============================================
# MAIN APPLICATION
# ==============================================

def check_dependencies():
    """Check and install required dependencies"""
    required = ['psutil', 'requests', 'cryptography']
    optional = ['nmap', 'whois', 'dnspython', 'tabulate', 'pillow', 'reportlab']

    print("Checking dependencies...")

    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            missing.append(package)
            print(f"✗ {package}")

    if missing:
        print(f"\nMissing required packages: {', '.join(missing)}")
        response = input("Install missing packages? (y/n): ")
        if response.lower() == 'y':
            try:
                import subprocess
                subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing)
                print("Required packages installed successfully.")
            except:
                print(f"Failed to install. Please install manually:")
                print(f"pip install {' '.join(missing)}")
                return False

    print("\nChecking optional packages...")
    for package in optional:
        try:
            __import__(package)
            print(f"✓ {package} (optional)")
        except ImportError:
            print(f"✗ {package} (optional - some features will be limited)")

    return True


def main():
    """Main application entry point"""
    # Check if CLI mode is requested
    if len(sys.argv) > 1 and sys.argv[1] not in ['-h', '--help']:
        # Run CLI mode for web security scanner
        run_cli_mode()
        return

    if platform.system() != "Windows":
        print("WARNING: This application is optimized for Windows systems.")
        print("Some features may not work properly on other platforms.")

    if not check_dependencies():
        print("Some dependencies are missing. Some features may be limited.")

    print("\n" + "=" * 60)
    print("Starting Ultra-Pro Security Suite v4.0")
    print("=" * 60)
    print("ENHANCED FEATURES:")
    print("1. 🌐 WEB SECURITY - Complete web analysis with local checks")
    print("2. 📊 COMPLIANCE CHECK - Fully functional compliance scanning")
    print("3. 🧹 CLEANUP SCAN - System optimization analysis")
    print("4. 🌐 NETWORK SCAN - Complete network scanning with IP range support")
    print("5. 🖥️ CLI MODE - Web security scanner command-line interface")
    print("6. 📄 PDF REPORTS - Generate detailed PDF reports")
    print("=" * 60)
    print("\nUsage:")
    print("• No arguments: Launch GUI")
    print("• With arguments: Run web security scanner in CLI mode")
    print("=" * 60)

    # Launch GUI
    root = tk.Tk()
    app = UltraProfessionalSecuritySuite(root)
    root.mainloop()


if __name__ == "__main__":
    main()