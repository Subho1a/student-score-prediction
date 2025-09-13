from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model
with open('Student_model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # ✅ Get form data (must match input names in index.html)
        hours_studied = float(request.form['hours_studied'])
        sleep_hours = float(request.form['sleep_hours'])
        attendance_percent = float(request.form['attendance_percent'])
        previous_scores = float(request.form['previous_scores'])

        print(f"Form data received: {hours_studied}, {sleep_hours}, {attendance_percent}, {previous_scores}")

        # ✅ Features must match the trained model input order
        features = [[hours_studied, sleep_hours, attendance_percent, previous_scores]]
        prediction = model.predict(features)[0]
        prediction = float(round(prediction, 2))

        print(f"Prediction result: {prediction}")

        # ✅ If AJAX request → return JSON
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            response = jsonify({'prediction': prediction})
            response.headers['Content-Type'] = 'application/json'
            return response

        # ✅ Else → render template with results
        result = render_template(
            'index.html',
            prediction=prediction,
            hours_studied=hours_studied,
            sleep_hours=sleep_hours,
            attendance_percent=attendance_percent,
            previous_scores=previous_scores
        )
        print("Template rendered successfully")
        return result

    except ValueError as e:
        error_msg = str(e)
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            response = jsonify({'error': error_msg})
            response.headers['Content-Type'] = 'application/json'
            return response
        return render_template('index.html', error=error_msg)

    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        print(error_msg)
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            response = jsonify({'error': error_msg})
            response.headers['Content-Type'] = 'application/json'
            return response
        return render_template('index.html', error=error_msg)


if __name__ == '__main__':
    app.run(debug=True)
