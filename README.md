# Tools

## [1] ScanPorts
Escaneo de puertos abiertos con **nmap**, y ejecucion de **lsof** para obtencion de servicios ejecutandose en ese puerto.

### - Ejecucion
``` python
python3 scanPorts.py
```
### - Resultado si hay puertos abiertos
``` bash
[#] Comando: apache2
[#] PID: 1127
[#] Usuario: www-data
[#] Tipo: ipv4
```
### - Resultado si no hay puertos abiertos
``` bash
[x] No hay puertos abiertos.
```