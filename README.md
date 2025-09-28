# 🩺 Medical Cost Prediction API

A FastAPI application that predicts medical insurance costs using a trained Random Forest Regression model. The model pipeline includes preprocessing, so you can send raw input data directly.

---

## 🚀 Features

- **Predict medical insurance costs** using:
  - `age`: Age of the individual
  - `sex`: "male" or "female"
  - `bmi`: Body Mass Index
  - `children`: Number of children
  - `smoker`: "yes" or "no"
  - `region`: "southwest", "southeast", "northwest", "northeast"
- **Preprocessing pipeline**:
  - `OrdinalEncoder` for binary features (`sex`, `smoker`)
  - `OneHotEncoder` for multi-class feature (`region`)
  - `StandardScaler` for numerical features (`age`, `bmi`, `children`)
- **Random Forest Regressor** for robust predictions

---

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone <URL OF THIS REPO>
   cd Medical-Cost-Prediction
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3.10 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI app:**
   ```bash
   uvicorn app:app --reload
   ```your-repo-url

---

## 📋 Usage

- Access the interactive API docs at:  
  [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

- Example request body:
  ```json
  {
    "age": 45,
    "sex": "male",
    "bmi": 27.5,
    "children": 2,
    "smoker": "yes",
    "region": "southeast"
  }
  ```

---

## 📁 Project Structure

```
Medical-Cost-Prediction/
│── app.py               # FastAPI app
│── model.pkl            # Trained pipeline
│── requirements.txt     # Dependencies
│── render.yaml          # Render deployment config
│── README.md            # Project description
```

---

## 👤 Author

**Ali Hasnain**  
_Data Science & ML Enthusiast_  
[LinkedIn](https://www.linkedin.com/in/ali-husnian01/)