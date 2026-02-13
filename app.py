from flask import Flask,request,render_template
import joblib
import numpy as np

with open("house_price_model.joblib","rb") as file:
    model = joblib.load(file)

app = Flask(__name__)

@app.route("/")

def home():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])

def predict():
    try:
        area=float(request.form['area'])
        prediction=model.predict([[area]])
        output=round(prediction[0],5)
        return render_template("index.html",prediction_text=f"Predicted Price : $ {output}")
    except Exception as e:
        return render_template("index.html",prediction_text=f'Error : {str(e)}')

if __name__ == "__main__":
    app.run(debug=True)