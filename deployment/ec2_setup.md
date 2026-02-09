## 🚀 Deployment

The Bad Debt Prediction System is deployed on **AWS EC2** using **Streamlit** for real-time inference.

### Infrastructure
- **Cloud Provider:** AWS
- **Instance Type:** t3.micro
- **Operating System:** Amazon Linux 2023
- **Python Version:** 3.11
- **Application Framework:** Streamlit
- **ML Stack:** XGBoost (CPU-only), scikit-learn

---

### Deployment Steps

1. **Launch EC2 Instance**
   - Create an EC2 instance with Amazon Linux
   - Configure Security Group to allow:
     - SSH (Port 22)
     - Streamlit App (Port 8501)

2. **Connect to EC2**
   ```bash
   ssh -i select.pem ec2-user@<EC2_PUBLIC_IP>

3. **Upload project files**
    - scp -i select.pem bad_debt_app.zip ec2-user@<EC2_PUBLIC_IP>:~
    - unzip bad_debt_app.zip
    - cd "Bad Debt Prediction System"

4. **Create Virtual Environment**
    python3.11 -m venv venv
    source venv/bin/activate

5. **Install Dependencies**(CPU only)
    pip install --no-cache-dir \
    "numpy<2.0" pandas==2.1.4 scikit-learn==1.8.0 \
    streamlit==1.31.1 joblib==1.3.2 python-dotenv==1.0.1
    pip install --no-cache-dir --no-deps xgboost==3.1.2


6. **Run Streamlit App**
    cd app
    streamlit run app.py --server.port 8501 --server.address <EC2_PUBLIC_IP> 

7. **Access the App**
    - Open a web browser and navigate to `http://<EC2_PUBLIC_IP>:8501`