# 💗 Heart Disease Prediction System

A machine learning based web application for predicting the possibility of heart disease from patient health information.

## Features
- User registration and login
- Dashboard to enter patient health details
- Heart disease prediction with a clear positive / negative result
- Model accuracy display

## Tech Stack
- **Language:** Python
- **Backend:** Flask
- **Machine Learning:** scikit-learn (trained model saved as `heart_model.pkl`)
- **Frontend:** HTML, CSS
- **Dataset:** UCI Heart Disease dataset (`heart+disease.zip`)

## Project Structure
```
Heart_Prediction/
├── static/               # CSS and static files
├── templates/            # HTML pages
├── app.py                # Main Flask application
├── heart_model.pkl       # Trained ML model
├── accuracy.txt          # Model accuracy
├── heart+disease.zip     # Dataset
├── requirements.txt      # Python dependencies
└── README.md
```

## Screenshots

### Register
![Register](register.png)

### Login
![Login](login.png)

### Dashboard
![Dashboard](dashboard.png)

### Positive Prediction
![Positive Prediction](positive_prediction_page.png)
![Positive Result](positive_result.png)

### Negative Prediction
![Negative Prediction](negative_prediction_page.png)
![Negative Result](negative_result.png)

### Model Accuracy
![Accuracy](accuracy.png)

## How to Run

1. Clone the repository
```
git clone https://github.com/reshmika2020/Heart_Prediction.git
cd Heart_Prediction
```

2. Install dependencies
```
pip install -r requirements.txt
```

3. Run the application
```
python app.py
```

4. Open your browser and go to `http://127.0.0.1:5000`

## Disclaimer
This project is for educational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.

## Author
**reshmika2020**
- GitHub: [@reshmika2020](https://github.com/reshmika2020)
