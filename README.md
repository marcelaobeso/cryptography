# Chryptography

## Setup — create a Python virtual environment and install dependencies

1. From the project root, check your Python version:
```bash
python3 --version
```

2. Create a virtual environment (use `.venv` or a name you prefer):
```bash
python3 -m venv .venv
```

3. Activate the virtual environment:
- macOS / Linux:
```bash
source .venv/bin/activate
```
- Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
- Windows Command Prompt:
```cmd
.venv\Scripts\activate.bat
```

4. Upgrade pip and install project requirements:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. (Optional) If you add or change dependencies, update `requirements.txt`:
```bash
pip freeze > requirements.txt
```

6. When finished, deactivate the venv:
```bash
deactivate
```

## How to run Hash or Encryption files:

run the following command for hash:
1. You need to move to the modules directory:
```bash
cd modules
```
2. Form the modules directory you now can run: 
```bash
python hash.py
```
or
```bash
python encryption.py
```

The files used for this example are located on the `sample_files` directoy