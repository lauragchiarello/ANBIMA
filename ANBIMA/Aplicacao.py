import subprocess
import sys

# Lista de scripts a serem executados
scripts = ["VNA_anbima.py", "PU_anbima.py"]

for script in scripts:
    print(f"Executando {script} ...")
    try:
        subprocess.run([sys.executable, script], check=True)
        print(f"{script} executado com sucesso!\n")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar {script}: {e}\n")

print("✅ Todos os scripts foram executados!")