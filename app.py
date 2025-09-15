from flask import Flask, render_template, request
import numpy as np
import pickle

# Initialize Flask app
app = Flask(__name__)

# Load the trained model
model = pickle.load(open('Liver2.pkl', 'rb'))

@app.route('/', methods=['GET'])
def home():
    """Render the home page with input form"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle form submission and return prediction"""
    if request.method == 'POST':
        try:
            # Get form data
            Age = int(request.form['Age'])
            Gender = int(request.form['Gender'])   # Male = 1, Female = 0
            if Gender not in [0, 1]:
                raise ValueError("Gender should be 0 (Female) or 1 (Male).")

            Total_Bilirubin = float(request.form['Total_Bilirubin'])
            Alkaline_Phosphotase = int(request.form['Alkaline_Phosphotase'])
            Alamine_Aminotransferase = int(request.form['Alamine_Aminotransferase'])
            Aspartate_Aminotransferase = int(request.form['Aspartate_Aminotransferase'])
            Total_Protiens = float(request.form['Total_Protiens'])
            Albumin = float(request.form['Albumin'])
            Albumin_and_Globulin_Ratio = float(request.form['Albumin_and_Globulin_Ratio'])

            # Arrange values for prediction
            values = np.array([[Age, Gender, Total_Bilirubin, Alkaline_Phosphotase,
                                Alamine_Aminotransferase, Aspartate_Aminotransferase,
                                Total_Protiens, Albumin, Albumin_and_Globulin_Ratio]])

            # Make prediction
            prediction = model.predict(values)[0]   # Get first value

            # Map numeric prediction to text
            if prediction == 1:
                result_text = "Patient is likely to have Liver Disease"
            elif prediction == 2:
                result_text = "Patient is Healthy"
            else:
                result_text = f"Unknown Prediction: {prediction}"

            # Return result page
            return render_template('result.html', prediction=result_text)

        except Exception as e:
            # Handle errors gracefully
            error_message = str(e)
            return render_template('error.html', error_message=error_message)

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)
