# 📘 LZW Compression & Decompression Web App

A Flask-based web application implementing the **Lempel–Ziv–Welch (LZW) Lossless Compression Algorithm** with step-by-step encoding and decoding tables.

This project demonstrates how LZW dynamically builds a dictionary during compression and reconstructs the original string during decompression.

---

## 🚀 Features

- 🔹 LZW Compression
- 🔹 LZW Decompression
- 🔹 Step-by-step Encoding Table (S, K, Output, Code, String)
- 🔹 Step-by-step Decoding Table
- 🔹 Dynamic Dictionary Creation
- 🔹 Compression Ratio Calculation
- 🔹 Dockerized for Deployment

---

## 🧠 Algorithm Overview

### 🔹 Compression

1. Initialize dictionary with unique characters from input.
2. Read input string character by character.
3. If `s + c` exists in dictionary:
   - Set `s = s + c`
4. Else:
   - Output code for `s`
   - Add `s + c` to dictionary with new code
   - Set `s = c`
5. Output final `s`.

---

### 🔹 Decompression

1. Initialize dictionary same as encoder.
2. Read first code.
3. For each next code:
   - If code exists → retrieve entry.
   - Else → special case (`s + first_char(s)`).
4. Add new string to dictionary.
5. Continue until EOF.

---

## 🏗 Project Structure

lzw-app/

├── app.py  
├── Dockerfile  
├── requirements.txt  
│  
├── templates/  
│   └── index.html  
│  
└── static/  
    └── style.css  

---

## ⚙️ Local Setup (Conda Recommended)

### 1️⃣ Create Environment

conda create -n lzw_env python=3.11  
conda activate lzw_env  

### 2️⃣ Install Dependencies

pip install -r requirements.txt  

### 3️⃣ Run Application

python app.py  

Open in browser:

http://localhost:5000  

---

## 🐳 Docker Setup

### 1️⃣ Build Image

docker build -t lzw-app .  

### 2️⃣ Run Container

docker run -p 5000:5000 lzw-app  

Open:

http://localhost:5000  

---

## ☁️ Push to Docker Hub

Tag image:

docker tag lzw-app <your-dockerhub-username>/lzw-app:latest  

Login:

docker login  

Push:

docker push <your-dockerhub-username>/lzw-app:latest  

---

## 📊 Example

Input:

ABABBABCABABBA  

Output:

- Compressed Codes  
- Decompressed String  
- Compression Table  
- Decompression Table  
- Compression Ratio  

---

## 📈 Output Includes

- Original Text  
- Compressed Codes  
- Decompressed Text  
- Compression Ratio  
- Full Encoding Table  
- Full Decoding Table  

---

## 🛠 Technologies Used

- Python 3.11  
- Flask  
- HTML  
- CSS  
- Docker  

---

## 📚 Concepts Covered

- Lossless Compression  
- Dictionary-based Encoding  
- Dynamic Code Table Expansion  
- Prefix Property  
- Data Transmission Efficiency  

---

## 👨‍💻 Author

Rahul R Nayak  
AI & ML Engineering  
Data Analytics | Machine Learning | Systems  

---

## 📄 License

This project is for educational and academic purposes.