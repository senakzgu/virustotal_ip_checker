# VirusTotal IP Checker

This is a lightweight Python application that analyzes a list of IP addresses using the [VirusTotal Public API](https://developers.virustotal.com/reference/ip-object). It queries each IP address, stores the responses, and categorizes them based on their threat classification.

> ⚠️ **This project uses the standard free API key with strict rate limits (4 req/min, 500/day).** For large-scale use, consider upgrading to a premium key.

---

## 📁 Project Structure

```
virustotal_ip_checker/
│
├── app/
│   ├── main.py                 # Core logic for processing IPs
│   ├── core/
│   │   └── config.py           # Loads environment variables
│   ├── services/
│   │   └── virustotal.py       # API interaction logic
│   ├── utils/
│   │   └── file_ops.py         # File reading/writing helpers
│   └── data/
│       ├── ips.txt             # Input list of IPs (one per line)
│       ├── malicious_ips.txt   # IPs flagged as malicious or suspicious
│       ├── not_found_ips.txt   # IPs not found in VirusTotal
│       └── responses/          # Raw JSON API responses
│
├── run.py                      # Entry point to run the app
├── .env                        # Environment file for VT_API_KEY
├── .gitignore                  # Git ignore rules
└── requirements.txt            # Python dependencies
```

---

## ⚙️ Features

- ✅ Read IPs from a file
- ✅ Query VirusTotal API for each IP
- ✅ Respect public API rate limits (4 requests/min)
- ✅ Save flagged IPs to `malicious_ips.txt`
- ✅ Save unknown IPs to `not_found_ips.txt`
- ✅ Dump full JSON responses to `responses/`

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/virustotal_ip_checker.git
cd virustotal_ip_checker
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` File

```env
VT_API_KEY=your_virustotal_api_key_here
```

### 4. Add IPs to `app/data/ips.txt`

```txt
8.8.8.8
1.1.1.1
177.179.101.232
```

### 5. Run the App

```bash
python run.py
```

---

## 📌 Notes

- A delay of 15 seconds is added between API calls to comply with rate limits.
- The application is designed for educational and personal research use only.
- Do not use this for commercial purposes unless you have a premium VirusTotal license.

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
