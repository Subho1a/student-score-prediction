# Student Score Prediction Web Application

This is a simple web application that predicts student scores based on various factors using a pre-trained machine learning model.

## Features

- Predicts student scores based on:
  - Hours studied
  - Sleep hours
  - Attendance percentage
  - Previous scores
- Simple and intuitive user interface
- Instant prediction results

## Requirements

- Python 3.8 or higher
- Flask
- NumPy
- scikit-learn

## Installation

1. Clone this repository or download the files
2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:

```bash
python app.py
```

2. Open your web browser and go to `http://127.0.0.1:5000/`
3. Enter the student details in the form and click "Predict Score"

## Deployment

This application can be deployed to platforms like Heroku, AWS, or Azure with minimal configuration.




## Model Information

The prediction model is a Linear Regression model trained on student performance data. The model considers four key features:

- Hours studied: Daily study hours
- Sleep hours: Daily sleep hours
- Attendance percentage: Class attendance percentage
- Previous scores: Average of previous test scores

## License

MIT