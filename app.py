from flask import Flask, render_template, request, send_file, flash
import pandas as pd
import os
import sqlite3
from werkzeug.utils import secure_filename
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key'  
UPLOAD_FOLDER = './uploads'
ALLOWED_EXTENSIONS = {'csv'}
DATABASE = 'database.db'

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

class PrivacyControl:
    def __init__(self):  
        self.settings = {
            'medical': {'name': True, 'email': False, 'address': False, 'age': True, 'diagnosis': True},
            'advertising': {'name': True, 'email': False, 'address': False, 'age': True, 'interests': True},
            'research': {'name': True, 'email': False, 'address': False, 'age': True, 'study_type': True},
            'financial': {'name': True, 'email': False, 'address': False, 'age': True, 'account_number': True}
        }

    def get_privacy_settings(self, context):
        return self.settings.get(context, {})

def bucketize_age(age):
    if age < 100:
        return f"{(age // 6) * 6}-{(age // 6 + 1) * 6 - 1}"
    else:
        return "100+"  

def adaptive_anonymization(data, context):
    privacy_control = PrivacyControl()
    privacy_settings = privacy_control.get_privacy_settings(context)

    for column in data.columns:
        if column not in privacy_settings or not privacy_settings[column]:
            data[column] = "ANONYMIZED"  
        elif column == 'age':
            if context in ['medical', 'research']:
                data['age'] = data['age'].apply(bucketize_age)
            else:
                data['age'] = data['age'].apply(lambda x: f"{(x // 10) * 10}-{(x // 10 + 1) * 10 - 1}")
        elif column == 'name':
            data['name'] = data['name'].apply(lambda x: f"user{random.randint(1, 100)}")  
        elif column == 'account_number' and context == 'financial':
            data['account_number'] = data['account_number'].apply(lambda x: f"XXXXXX{str(x)[-4:]}")
    
    return data 

def apply_privacy_controls(data, context):
    privacy_control = PrivacyControl()
    privacy_settings = privacy_control.get_privacy_settings(context)

    for column in data.columns:
        if column not in privacy_settings or not privacy_settings[column]:
            data[column] = "ANONYMIZED"
    return data

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS data (
                        id INTEGER PRIMARY KEY,
                        name TEXT,
                        email TEXT,
                        address TEXT,
                        age INTEGER)''')
        conn.commit()

def insert_data_to_db(data):
    try:
        with sqlite3.connect(DATABASE) as conn:
            c = conn.cursor()
            for index, row in data.iterrows():
                c.execute('INSERT INTO data (name, email, address, age) VALUES (?, ?, ?, ?)', 
                          (row['name'], row['email'], row['address'], row['age']))
            conn.commit()
    except sqlite3.Error as e:
        flash(f"Error inserting data into database: {str(e)}", 'danger')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['file']
        context = request.form['context']

        if file and allowed_file(file.filename):
            try:
                data = pd.read_csv(file)
                data_with_privacy = apply_privacy_controls(data.copy(), context)
                data_anonymized = adaptive_anonymization(data_with_privacy, context)
                insert_data_to_db(data_anonymized)
                processed_filename = f"processed_{secure_filename(file.filename)}"
                processed_file_path = os.path.join(app.config['UPLOAD_FOLDER'], processed_filename)
                data_anonymized.to_csv(processed_file_path, index=False)
                storage_file_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename))
                if os.path.exists(storage_file_path):
                    print(f"File exists: {storage_file_path}")
                    os.remove(storage_file_path)
                else:
                    print(f"File not found: {storage_file_path}")
                return render_template('index.html', filename=processed_filename)

            except Exception as e:
                flash(f"Error processing file: {str(e)}", 'danger')
                return render_template('index.html')
        else:
            flash('Invalid file format. Please upload a CSV file.', 'danger')
            return render_template('index.html')
    return render_template('index.html')


@app.route('/download/<filename>')
def download_file(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return render_template('file_not_found.html', filename=filename)

if __name__ == '__main__':
    init_db()  
    app.run(debug=True)
