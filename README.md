## 🔐 SecuPass-Analyzer



## 📌 Description

SecuPass-Analyzer is a Python-based password security tool that identifies weak and compromised passwords using real-world leaked datasets (`rockyou.txt`) and evaluates password strength based on industry-standard security practices.

---

## 🚀 Features

* 🔍 Detects passwords found in leaked datasets (`rockyou.txt`)
* 🔐 Evaluates password strength (Weak / Medium / Strong)
* 💡 Provides actionable suggestions to improve security
* ⚡ Efficient handling of large password lists
* 🧠 Implements real-world security logic (breach check → complexity check)

---

## 🛠️ Technologies Used

* Python 3
* Regular Expressions (re)
* Linux Wordlists (`rockyou.txt`)

---

## ⚙️ How It Works

```text
User Input Password
        ↓
Check in rockyou.txt
        ↓
YES → Very Weak ❌ (STOP)
        ↓
NO
        ↓
Check complexity rules
        ↓
Weak / Medium / Strong
```

---

## 📂 Project Structure

```
SecuPass-Analyzer/
│── SecuPass-Analyzer.py
│── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/jaygohelceh/SecuPass-Analyzer.git
cd SecuPass-Analyzer
```

### 2. Ensure rockyou.txt is available or Download 

```bash
wget https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
```


### 3. Run the script

```bash
python3 SecuPass-Analyzer.py
```

---

## 📊 Example

### Input

```
password123
```

### Output

```
Strength: Very Weak ❌
Reason: Password found in rockyou.txt
```

---

## 💡 Suggestions Output Example

```
Strength: Weak ❌
Suggestions:
- Use at least 8 characters
- Add uppercase letters
- Include numbers
- Add special characters
```

---

## ⚠️ Disclaimer

This project is intended for **educational and ethical use only**. Do not use it for unauthorized activities.

---


## 👨‍💻 Author

* Jay Gohel

---

## ⭐ Contribute

Feel free to fork this repository and improve it!
