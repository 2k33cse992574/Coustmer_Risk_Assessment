# AI-Based Customer Risk Assessment Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)

**Customer Risk Assessment Platform** is a machine-learning-driven web application designed to help financial analysts and compliance officers evaluate the risk profile of customers. By analyzing transactional patterns, sanctions exposure, and corporate status, the platform provides a quantitative risk score and actionable analyst recommendations in real time.

## ✨ Core Features

- **Predictive Risk Scoring:** Utilizes a trained Logistic Regression model (via Scikit-Learn) to output a risk score from 0-100.
- **Automated Risk Bounding:** Categorizes customers into **Low**, **Medium**, or **High** risk bands automatically.
- **Analyst Action Logic:** Provides specific next-step recommendations (e.g., "Enhanced Due Diligence" or "Immediate Investigation") based on the risk band.
- **RESTful API:** A Flask-based backend that accepts customer data via JSON and returns detailed risk analytics.
- **Intuitive Web Interface:** A simple, data-driven frontend for quick assessments and results visualization.

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Flask-CORS.
- **Machine Learning:** Scikit-Learn, NumPy, Pickle.
- **Data Preprocessing:** Standard Scaling (via `scaler.pkl`).
- **Frontend:** HTML, CSS, JavaScript (via Flask Jinja templates).

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- pip (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/2k33cse992574/Coustmer_Risk_Assessment.git
   cd Coustmer_Risk_Assessment
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```
   *The app will be available at `http://localhost:5000`.*

## 📝 License
This project is open-source.
