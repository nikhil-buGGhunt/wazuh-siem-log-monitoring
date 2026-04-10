# 🛡️ SIEM Log Monitoring & Threat Detection (Wazuh Simulation)

## 📌 Project Overview
This project demonstrates a simplified implementation of Security Information and Event Management (SIEM) using log analysis techniques. It simulates how security tools detect and respond to suspicious activities in system logs.

---

## 🎯 Objectives
- Monitor system logs for suspicious activity  
- Detect brute force login attempts  
- Generate alerts for potential security threats  
- Understand SIEM concepts in a practical way  

---

## 🛠️ Tools & Technologies
- Python (Log Analysis Script)  
- Sample Log Data  
- Git & GitHub  

---

## ⚙️ How It Works

1. A sample log file is created with system activity  
2. A Python script scans the logs  
3. The script detects:
   - Failed login attempts  
   - Alert messages  
4. If multiple failed attempts occur, it flags a **possible brute force attack**  

---

## 🚨 Detection Logic

- Counts failed login attempts  
- Identifies alert-level logs  
- Triggers warning if threshold is exceeded  

---

## ▶️ How to Run

```bash
python log-analyzer.py