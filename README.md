# 🗂️ File Organizer

## 📦 Overview
A lightweight Python utility that auto-sorts files in a target directory (default: `~/Downloads`) into categorized subfolders based on extension. Built-in logging captures operations and failures for auditability.

## ⚙️ Configuration & Usage
- **Target directory**: configured via  
  ```python
  directory = os.path.join(os.path.expanduser("~"), "Downloads")
  ```

## 📝 Logging & Error Handling
Console output at INFO+; full detail written to file_organizer.log in the target directory.

Rotating file log: 5 MB max, 3 backups.

Errors (e.g., permission issues, move failures) are logged with stack traces for diagnostics.

## 🚀 Extension & Contribution
Easily extended: override the directory, expand extensions_folder_dict, or add CLI flags.

Suggested enhancements: dry-run mode, custom rules, unit tests, CLI interface.

Contributions: fork, implement improvement, submit a concise PR.

License: MIT