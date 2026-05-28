# 🌱 Precision Agriculture: Crop Recommendation System

A modern, machine learning-powered web application that helps farmers and agricultural researchers predict the most suitable crop to grow based on specific soil and environmental conditions. 

📊 **[Live Web Application Link](https://my-crop-app1.streamlit.app/)**

---

## 🚀 Features
* **Interactive Dashboard:** Built with a clean, professional user interface using Streamlit.
* **Real-time AI Predictions:** Uses a trained Machine Learning model to analyze soil nutrients and instantly recommend the optimal crop.
* **Environmental Analysis:** Multi-variable input including Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, Soil pH, and Rainfall.
* **Responsive UI/UX:** Features a beautiful agricultural background design and smooth sidebar navigation.

---

## 🛠️ Tech Stack & Tools
* **Language:** Python
* **Frontend Framework:** Streamlit
* **Machine Learning:** Scikit-Learn
* **Data Manipulation:** Pandas
* **IDE:** VS Code
* **Version Control & Hosting:** GitHub & Streamlit Cloud

---

## 📁 Project Structure
* `app.py` - The main Python file containing the Streamlit interactive dashboard code.
* `crop_model.pkl` - The trained, exported Machine Learning model file.
* `requirements.txt` - The list of standard Python libraries required to run the application on the cloud.
* `Data.csv` - The agricultural dataset used for the model's environment setup.

---

## 💻 How to Run Locally

If you want to run this project on your own local computer using VS Code, follow these steps:

1. Clone or download this repository to your computer.
2. Open the project folder in VS Code.
3. Open your terminal and install the required libraries:
   pip install -r requirements.txt
4. Launch the local Streamlit server:
   streamlit run app.py
