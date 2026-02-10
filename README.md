# 🍽️ Restaurant Intelligence System

An end-to-end **Restaurant Intelligence System** that integrates multiple machine learning tasks into a single application for restaurant analytics and recommendations.

---

## 🚀 Features

- **Restaurant Rating Prediction**  
  Predicts aggregate restaurant ratings using regression models.

- **Restaurant Recommendation System**  
  Content-based recommendations based on cuisine and price range.

- **Cuisine Classification**  
  Classifies restaurants into cuisine categories using supervised ML.

- **Location-Based Analytics**  
  Analyzes restaurant distribution and insights using geographical data.

---

## 🗂️ Project Structure

```
RESTAURANT-INTELLIGENT-SYSTEM/
│
├── api/
│   └── app.py
│
├── core/
│   └── preprocessing.py
│
├── services/
│   ├── rating_service.py
│   ├── recommendation_service.py
│   ├── cuisine_service.py
│   └── location_analytics_service.py
│
├── models/
│   ├── rating_model.pkl
│   ├── cuisine_model.pkl
│   ├── encoders.pkl
│   └── scaler.pkl
│
├── data/
│   ├── raw/
│   │   └── dataset.csv
│   └── processed/
│       └── cleaned_data.csv
│
├── ui/
│   ├── index.html
│   └── src/
│       ├── script.js
│       └── styles.css
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

- **Python**
- **FastAPI**
- **Scikit-learn**
- **Pandas, NumPy**
- **HTML, CSS, JavaScript**

---

## ▶️ Setup & Run

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the application
```bash
uvicorn api.app:app --reload
```

### API Documentation
```
http://127.0.0.1:8000/docs
```

---

## 📊 Machine Learning Techniques

- Regression for rating prediction  
- Content-based filtering for recommendations  
- Classification for cuisine detection  
- Geographical data analysis  

---

## 👤 Author

**Sanjay A**

---

## ⭐ Status

✔ Complete  
✔ Functional  
✔ GitHub-ready  
