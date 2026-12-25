import subprocess

def is_host_up(target: str) -> bool:
    result = subprocess.run(
        ["ping", "-n", "1", target],
        capture_output=True,
        text=True
    )
    return result.returncode == 0

target = input("Enter an IP or hostname you own/test: ").strip()

if is_host_up(target):
    print(f"[+] {target} is reachable")
else:
    print(f"[-] {target} did not respond")
