# 🚨 Quantum-Resilient IoT Intrusion Detection System (IDS)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)
[![Scapy](https://img.shields.io/badge/Scapy-2.x-green.svg)](https://scapy.net/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red.svg)](https://streamlit.io/)
[![liboqs](https://img.shields.io/badge/liboqs-0.9.x-purple.svg)](https://openquantumsafe.org/)

## 📋 Project Overview

This capstone project implements a **Co-Evolutionary IoT Intrusion Detection System (IDS)** that leverages machine learning for real-time anomaly detection in IoT networks. The system is fortified with **Post-Quantum Cryptography (PQC)** to ensure secure communication against future quantum threats. It features a distributed architecture with an agent for packet analysis, a secure server for data aggregation, and an interactive web dashboard for monitoring.

### 🎯 Key Features
- 🔍 **Real-time Packet Sniffing**: Captures and analyzes IoT network traffic using Scapy.
- 🧠 **Machine Learning Inference**: Utilizes a trained Keras model for intrusion detection.
- 🔐 **Quantum-Safe Security**: Employs hybrid PQC (Kyber768 KEM + Dilithium2 signatures) combined with classical AES-GCM encryption.
- 📊 **Adaptive Learning**: Co-evolutionary model updates strategies based on performance metrics.
- 🌐 **Web Dashboard**: Streamlit-based interface for live alerts, metrics, and visualizations.
- 📈 **Comprehensive Reporting**: Includes training notebooks, confusion matrices, and classification reports.

## 🏗️ System Architecture

```mermaid
graph TD
    A[IoT Devices] --> B[Packet Sniffer (Scapy)]
    B --> C[Feature Extractor]
    C --> D[Inference Engine (Keras Model)]
    D --> E[Alert Generation]
    E --> F[PQC Crypto Encryption]
    F --> G[Server (Socket)]
    G --> H[Dashboard (Streamlit)]
    H --> I[Real-time Alerts & Metrics]
```

### 🧩 Components Breakdown
- **Agent Module** (`Agent/`): Core IDS logic including packet sniffing, feature extraction, and inference.
- **Crypto Module** (`crypto/`): Handles classical and post-quantum cryptographic operations.
- **Server Module** (`Server/`): Manages secure client connections and data aggregation.
- **Model Files** (`Model_Keras/`, `Model_&_files/`): Trained models, scalers, and evaluation artifacts.
- **Training Reports** (`Training_Report/`): Jupyter notebook detailing the co-evolutionary training process.
- **liboqs** (`liboqs/`): Integrated quantum-resistant cryptographic library.

## 🛠️ Technology Stack

| Category | Technologies |
|----------|--------------|
| **Programming Language** | Python 3.8+ |
| **Machine Learning** | TensorFlow/Keras, Scikit-learn, Imbalanced-learn, NumPy |
| **Networking** | Scapy |
| **Cryptography** | liboqs (PQC), cryptography (AES-GCM) |
| **Web Framework** | Streamlit |
| **Data Processing** | Pandas, Joblib |
| **Visualization** | Matplotlib, Seaborn |
| **Development Tools** | Jupyter Notebook, VS Code |

## 🚀 How the Project Works

### 1. **Data Collection & Training**
   - IoT network traffic data is collected and preprocessed.
   - Features are extracted from packet headers (protocol, flags, lengths, etc.).
   - A co-evolutionary model is trained using federated learning-inspired techniques to detect anomalies.
   - The training process balances attacker and defender strategies for optimal performance.

### 2. **Real-time Detection**
   - The IDS agent continuously monitors network traffic.
   - Packets are captured using Scapy and features are extracted in real-time.
   - The trained Keras model classifies traffic as normal or malicious.
   - An adaptive inference engine updates detection strategies based on F1 scores.

### 3. **Secure Communication**
   - Detected alerts are encrypted using a hybrid PQC scheme:
     - **Key Exchange**: Kyber768 for post-quantum key encapsulation.
     - **Encryption**: AES-GCM for symmetric encryption of data.
     - **Signatures**: Dilithium2 for message authentication.
   - Encrypted alerts are transmitted to the central server via secure socket connections.

### 4. **Monitoring & Visualization**
   - The server decrypts incoming alerts and logs them to JSON Lines format.
   - A Streamlit dashboard provides real-time visualization of:
     - Live alerts feed
     - Performance metrics (decryption success, handshake stats)
     - Historical data analysis

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- CMake (for building liboqs)
- Virtual environment (recommended)

### Step-by-Step Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd Phase-1_Model_Build_and_Setup
   ```

2. **Set Up Virtual Environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. **Install Python Dependencies**
   ```bash
   pip install tensorflow scikit-learn imbalanced-learn scapy streamlit cryptography numpy pandas joblib matplotlib seaborn
   ```

4. **Build liboqs Library**
   ```bash
   cd liboqs
   mkdir build && cd build
   cmake ..
   make
   sudo make install  # May require admin privileges
   cd ../..
   ```

5. **Install Python liboqs Wrapper** (if not included)
   ```bash
   pip install liboqs-python
   ```

## 🚀 Running the Project

### Prerequisites for Running
- Ensure all dependencies are installed as per the Installation section above.
- Have the virtual environment set up.

### Step-by-Step Startup

1. **Activate the Virtual Environment**
   ```bash
   # On Windows
   .venv\Scripts\activate
   ```

2. **Start the Server** (in a new terminal window)
   ```bash
   # Terminal 1: Activate venv first
   .venv\Scripts\activate
   python Server/server.py
   ```
   The server will listen on port 9000 for incoming agent connections.

3. **Launch the Dashboard** (in another new terminal window)
   ```bash
   # Terminal 2: Activate venv first
   .venv\Scripts\activate
   streamlit run Server/dashboard.py
   ```
   The dashboard will be accessible at `http://localhost:8501`.

4. **Run the IDS Agent** (in a third new terminal window)
   ```bash
   # Terminal 3: Activate venv first
   .venv\Scripts\activate
   python Agent/ids_agent.py
   ```
   The agent will start packet sniffing and begin monitoring for intrusions.

### System Flow
- The **Agent** captures packets, processes them, and sends encrypted alerts to the **Server**.
- The **Server** decrypts alerts and logs them to `alerts.jsonl` and `metrics.json`.
- The **Dashboard** reads these files and displays real-time updates.

### Stopping the Project

1. **Stop the IDS Agent**
   - In the agent terminal, press `Ctrl + C` to interrupt the process.

2. **Stop the Dashboard**
   - In the dashboard terminal, press `Ctrl + C` to stop the Streamlit server.

3. **Stop the Server**
   - In the server terminal, press `Ctrl + C` to close the socket connection.

4. **Deactivate the Virtual Environment**
   ```bash
   deactivate
   ```
   Run this in each terminal where the venv was activated.

### Troubleshooting
- If you encounter import errors, ensure all packages are installed in the activated venv.
- For liboqs issues, verify the library is built and installed correctly.
- Check that no other processes are using ports 9000 (server) or 8501 (dashboard).

## 📊 Model Training & Evaluation

The project includes a comprehensive training pipeline documented in `Training_Report/final-cdl-fl-work (1).ipynb`. Key aspects:

- **Dataset**: IoT traffic data with balanced classes using SMOTE oversampling.
- **Model Architecture**: Custom Keras model with enhanced attention layers.
- **Training Method**: Co-evolutionary approach simulating attacker-defender dynamics.
- **Evaluation Metrics**: F1-score, precision, recall, confusion matrix.

### Sample Results
- **Accuracy**: 95.2%
- **Macro F1-Score**: 94.8%
- **Key Findings**: The model effectively detects various IoT attack types including DDoS, injection, and spoofing.

## 🔧 Configuration

- **Model Paths**: Configured in `Agent/ids_agent.py` (points to `Model_Keras/` by default).
- **Server Settings**: Host and port defined in `Server/server.py`.
- **Crypto Parameters**: PQC algorithms (Kyber768, Dilithium2) set in `crypto/pqc_crypto.py`.
- **Dashboard Refresh**: Auto-updates every few seconds for real-time monitoring.

## 📈 Usage Examples

### Monitoring Network Traffic
```python
from Agent.ids_agent import capture_packets, extract_features
# Agent automatically starts sniffing and processing packets
```

### Encrypting Data
```python
from crypto.pqc_crypto import HybridCrypto
crypto = HybridCrypto()
encrypted = crypto.encrypt_data({"alert": "Intrusion detected"})
```

### Viewing Dashboard
Access `http://localhost:8501` after running the Streamlit app to view live metrics.

## 🤝 Contributing

1. Fork the repository.
2. Create a feature branch.
3. Commit changes with descriptive messages.
4. Push to the branch and create a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📚 References & Acknowledgments

- [liboqs: Open Quantum Safe](https://openquantumsafe.org/)
- [Scapy: Packet Manipulation](https://scapy.net/)
- [TensorFlow/Keras Documentation](https://www.tensorflow.org/)
- Research papers on Co-Evolutionary IDS and Post-Quantum Cryptography.

## 📞 Contact

For questions or collaborations, please reach out via the repository issues or email.

---

*Built with ❤️ for securing IoT ecosystems against evolving cyber threats.*