import urllib.request

url = "https://github.com"  # safe test site designed for learning

security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
]

req = urllib.request.Request(url, method="HEAD")
with urllib.request.urlopen(req, timeout=10) as response:
    print(f"URL: {url}")
    print(f"Status: {response.status}\n")

    for header in security_headers:
        value = response.headers.get(header)
        if value:
            print(f"[+] {header}: {value}")
        else:
            print(f"[-] {header}: MISSING")
