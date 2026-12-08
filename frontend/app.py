from flask import Flask,render_template,request
from datetime import datetime
import requests

backend_url = "http://localhost:9000"

app=Flask(__name__)


@app.route('/')
def home():
    day = datetime.now().strftime("%A")
    return render_template("index.html",day=day)


@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)
    requests.post(backend_url + '/submit', json=form_data)
    return 'Data submitted successfully!'

@app.route('/get_data')
def get_data():
    response = requests.get(backend_url + '/view')
    return response.json()
    

if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000,debug=True)