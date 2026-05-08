# 📂 Smart File Organizer

A lightweight, purely Python-based utility script to instantly clean up messy folders (like your Downloads directory) by automatically categorizing files and detecting duplicates.

---

## ✨ Features

- **Automated Sorting:**  
  Moves files into designated sub-folders (`Images`, `Documents`, `Videos`, `Music`, `Archives`, `Programs`) based on their extensions.

- **Duplicate Detection:**  
  Scans the organized files using secure SHA-256 hashing to find and flag exact duplicate files.

- **Action Logging:**  
  Maintains a detailed `organizer_log.txt` file so you always have a history of what was moved and where.

- **Zero Dependencies:**  
  Built entirely using Python's standard library. No `pip install` required!

---

## 🛠️ Project Structure

```text
SmartFileOrganizer/
│
├── organizer.py       # Main script to run the application
├── duplicates.py      # Logic for hashing and finding duplicate files
├── logger.py          # Logic for writing history to the text log
├── requirements.txt   # Dependency info
└── README.md          # Project documentation
```

---

## 🚀 How to Run

### Prerequisites

Make sure you have **Python 3.x** installed on your system.

---

### Execution Steps

1. Open your terminal or command prompt.

2. Navigate to the folder containing these scripts:

```bash
cd path/to/SmartFileOrganizer
```

3. Run the main organizer script:

```bash
python organizer.py
```

4. When prompted, paste the full path of the folder you want to organize.

Example:

```text
C:\Users\YourName\Downloads
```

---

## 📝 Example Output

```text
--- Smart File Organizer ---

Enter folder path to organize:
C:\Users\Om\Downloads

Organizing files in C:\Users\Om\Downloads...

Checking for duplicate files...

⚠️ Found 2 duplicate files!
Check 'organizer_log.txt' for exact paths.

Done! Your folder is successfully organized.
```

---

## 🤝 Contributing

Feel free to fork this project and submit pull requests if you'd like to add new categories or features!

---

## 📄 License

This project is open-source and available under the MIT License.