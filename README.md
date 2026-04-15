# 🎓 EduVault AI
**Bridging the Gap between Ambition and Affordability.**

EduVault AI is a unified student engagement ecosystem designed to turn fragmented study-abroad journeys into a seamless, AI-guided experience. Our platform integrates university discovery, ROI prediction, and education financing into a single **"Zero-Human"** loop.

---

## 🚀 Quick Start (Local Prototype)

### 1. Installation
Ensure you have Python installed, then set up your environment:
```bash
pip install -r requirements.txt
```
2. Run the API
Start the FastAPI backend server to enable the "Brain" of the project:

```Bash
uvicorn src.api.main:app --reload
```

3. ## Test the Functional Prototype
Once the server is running, you can test the core logic of our ROI Engine and Eligibility Logic using these local links:
```bash
Check ROI Estimate: http://127.0.0.1:8000/roi-estimate?university=Oxford%20University

Check Eligibility: http://127.0.0.1:8000/check-eligibility?name=Prabha&gpa=3.8&dream_country=USA
```
## 🏗️ Technical Architecture
Our system is designed for high performance and professional scalability:

* [cite_start]**Backend**: **FastAPI (Python)** for high-speed API endpoints[cite: 58, 64].
* [cite_start]**Containerization**: **Docker & Docker Compose** for production-ready deployment[cite: 59, 64].
* [cite_start]**Intelligence**: Modular **ROI Engine** & Predictive ML logic for salary estimation[cite: 63, 64].
* [cite_start]**Data**: **Vector-ready CSV Storage** for university and loan parameters[cite: 62, 64].

---

## 📂 Project Structure
Following a professional **Modular Architecture** to ensure clean code and easy mentorship:

* [cite_start]`src/api/`: FastAPI endpoints and routing[cite: 58].
* [cite_start]`src/models/`: Core AI/ML logic and ROI engines[cite: 63].
* `src/utils/`: Validation and helper functions.
* [cite_start]`data/`: University datasets and loan parameters[cite: 62].
* `docs/`: Detailed technical documentation and API guides.

---

## 🎯 Business Impact (Poonawalla Fincorp)
EduVault AI directly supports the lending lifecycle with **zero-human friction**:

* [cite_start]**Lead Generation**: Identifies and provides high-quality, pre-verified student leads[cite: 70, 87].
* [cite_start]**Efficiency**: Automates document verification and eligibility scoring to significantly reduce processing time[cite: 69, 71].
* [cite_start]**Conversion**: Builds deep student trust through transparent, data-backed ROI simulators[cite: 73, 74].