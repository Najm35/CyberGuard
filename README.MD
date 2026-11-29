🛡️ CyberGuard

File Integrity Monitoring System

CyberGuard is a Python-based desktop application designed to monitor file integrity using SHA-256 cryptographic hashing.

It helps detect changes in files by comparing their current hashes against previously saved baselines.

Features

- Scan selected folders.
- Calculate SHA-256 file hashes.
- Create and save file integrity baselines.
- Detect new files (NEW).
- Detect modified files (MODIFIED).
- Detect deleted files (DELETED).
- Generate JSON scan reports.
- Record application events using logging.
- Graphical user interface built with Tkinter.
- Background scanning using threading.

Technologies Used

- Python
- Tkinter
- SHA-256
- JSON
- Threading
- PyInstaller

Project Structure

CyberGuard/
├── Gui.py
├── main.py
├── core.py
├── scanner.py
├── integrity.py
├── database.py
├── reporter.py
├── logger.py
├── baselines/
├── logs/
├── reports/
├── requirements.txt
├── .gitignore
└── README.md

How It Works

1. Select a folder to scan.
2. CyberGuard discovers the files.
3. The application calculates SHA-256 hashes.
4. A baseline is saved for future comparisons.
5. Subsequent scans detect file changes.
6. A JSON report is generated.

Installation

Install the required dependency:

pip install -r requirements.txt

Running the Application

python Gui.py

Developer

Email: njm033472@gmail.com

Disclaimer

CyberGuard is a defensive file integrity monitoring tool intended for use on files and folders you own or are authorized to monitor.