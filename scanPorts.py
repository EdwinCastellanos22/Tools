import subprocess
import re

print("\n*** Servicios ejecutándose en localhost ***\n")

# Ejecutar nmap
nmap = subprocess.run(
    ["nmap", "-p-", "localhost"],
    capture_output=True,
    text=True
)

if nmap.returncode != 0:
    print("Error ejecutando nmap")
    exit()

data = nmap.stdout
services = {}


ports = re.findall(r"(\d+)/tcp\s+open", data)

if not ports:
    print("[x] No hay puertos abiertos.")
    exit()

for port in ports:
    print("=" * 80)
    print(f"Puerto {port}")

    lsof = subprocess.run(
        ["lsof", "-i", f":{port}"],
        capture_output=True,
        text=True
    )

    lines_full = lsof.stdout.splitlines()

    for line in lines_full[1:]:
        parts = line.split()
        pid = parts[1]
        command = parts[0]
        user = parts[2]
        tipe= parts[4]
        print(f"""
        [#] Comando: {command}
        [#] PID: {pid}
        [#] Usuario: {user}
        [#] Tipo: {tipe}
        """)