# 🧠 SentinelMind

SentinelMind is a **desktop security analysis and visualization platform** that helps SOC teams, researchers, and students analyze security logs, detect anomalies, and understand attack paths in an intuitive way.  

It combines a **FastAPI backend** for log parsing and enrichment with an **Electron frontend** that delivers interactive modules like **SentinelVision** (attack chain playback) and **ForensicMind** (AI-assisted investigation reports).

---

## 📝 Problem Statement

Modern organizations generate massive amounts of **system, application, and network logs**.  
Security analysts face three big challenges:
1. **Data Overload** – too many logs, not enough clarity.  
2. **Complex Threat Mapping** – difficult to trace how one suspicious event leads to another.  
3. **Communication Gap** – SOC teams need detailed views, while management prefers simple summaries.  

---

## 💡 Why SentinelMind?

SentinelMind addresses these challenges by providing:
- **Automated Log Processing** – converts raw logs into structured events.  
- **MITRE ATT&CK Mapping** – each event is enriched with tactics/techniques for faster incident triage.  
- **Visual Attack Chains** – graphs show how an attacker moved through the system (SentinelVision).  
- **AI-Enhanced Reports** – plain-English summaries + SOC-level details (ForensicMind).  
- **Cross-platform Desktop App** – packaged with Electron, easy to run on any machine with minimal setup.  

---

## 🎯 Use Cases

- 🔍 **SOC Analysts** – quickly visualize lateral movement, credential access, and exfiltration attempts.  
- 🏫 **Students & Researchers** – practice analyzing real log datasets with AI + MITRE context.  
- 🛡️ **Incident Responders** – generate quick investigation reports for decision-makers.  
- 📊 **Executives/Managers** – receive easy-to-understand summaries without deep technical jargon.  

---

## 🚀 Features
### 🔧 Backend (FastAPI + Python)
- Log ingestion & parsing (Windows Event Logs, CSVs, JSON logs, etc.)  
- Enrichment with contextual metadata  
- MITRE ATT&CK mapping  
- Timeline & graph JSON generation  
- Report generation (HTML + AI summaries)

### 💻 Frontend (Electron + JS)
- Dashboard to switch between modules  
- **SentinelVision** → Interactive attack chain playback  
- **ForensicMind** → SOC vs Easy Mode report viewer  

### 📦 Tech Stack
- **Backend**: Python 3.11+, FastAPI, Uvicorn, Pydantic  
- **Frontend**: Node.js, Electron  
- **Visualization**: Cytoscape.js for graph rendering  
- **UI**: HTML/CSS/Tailwind for dashboards  
---

## 📂 Project Structure  
```
SentinelMind/
│── dashy_vista/              # Visualization helpers
│── datalogs/                 # Collected / sample logs
│── electron/                 # Electron wrapper
│   ├── backend/              # Backend inside Electron (if used)
│   ├── frontend/             # Frontend assets inside Electron
│   └── SentinelMind/         # Main Electron app entry
│── MDE_Investigation_Package/ # Microsoft Defender dataset handlers
│── preprocessing/            # Data preprocessing scripts
│── SentinelMind_UI/          # UI modules (SentinelVision, ForensicMind, etc.)
│── .gitignore                # Git ignore rules
│── commands.txt              # Helper commands
│── requirements.txt          # Python dependencies
```

---

## 🛠 Development Notes
- Backend runs by default on **http://127.0.0.1:8000**  
- Frontend (Electron) serves the dashboard and loads modules  
- **CORS** is enabled for localhost so the UI can talk to FastAPI  
- Tested on **Python 3.11** and **Node.js 18+**  

---

## ⚡ Troubleshooting
- ❌ **`uvicorn` not found** → Make sure your venv (`snt`) is activated and dependencies installed.  
- ❌ **Graph not loading** → Check that the backend is running (`uvicorn` process) and CORS is set.  
- ❌ **Blank Electron window** → Run `npm install` inside `/electron` and restart.  

---

## 🛠 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/swrjks/SentinelMind.git
cd SentinelMind
```

### 2. Backend (Python + FastAPI)
```bash
# Create and activate virtual environment
python -m venv snt
snt\Scripts\activate   # On Windows

# Install dependencies
pip install -r requirements.txt

# Backend Environment Variables
# Inside electron/backend/ create a `.env` file and add:
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL_ID=gpt-4o-mini
APP_ENV=dev
```

### 3. Frontend (Electron)
```bash
cd electron
cd SentinelMind
npm install
npm start
```
Electron app will open with SentinelMind Dashboard.  
https://dashy-vista.vercel.app/

---

## 🎥 Demo:

<table>
  <tr>
    <td align="center">
      <a href="https://www.youtube.com/watch?v=ep3N_wRwrlI" target="_blank">
        <img src="https://img.youtube.com/vi/ep3N_wRwrlI/0.jpg" alt="SentinelMind Demo" width="300"/>
      </a>
      <br/>
      <b>SentinelMind | AI-Powered Cybersecurity Platform</b>
    </td>
  </tr>
</table>

✨ With **SentinelMind**, complex logs become clear stories, enabling better **security awareness and faster incident response**.
