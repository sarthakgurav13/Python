import platform
import psutil

print("processor : ",platform.processor())
print("Architecture : ",platform.machine())
print("physical Core : ",psutil.cpu_count(logical=False))
print("Logical Core : ",psutil.cpu_count(logical=True))