from flask import Flask, render_template, request, redirect, url_for,flash

app = Flask(__name__)

# Temporary storage (you can replace with database later)
donors = [{
            'name': "Gopi",
            'age': '25',
            'blood_group': 'o-',
            'location': 'Hyderabad',
            'phone': '8967436587'
        },
        {
            'name': "Naidu",
            'age': '28',
            'blood_group': 'A-',
            'location': 'Hyderabad',
            'phone': '9127436587'
        }, {
            'name': "Sandeep",
            'age': '25',
            'blood_group': 'AB-',
            'location': 'Viskapatnam',
            'phone': '9967432387'
        },]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        donor = {
            'name': request.form['name'],
            'age': request.form['age'],
            'blood_group': request.form['blood_group'],
            'location': request.form['location'],
            'phone': request.form['phone']
        }
        donors.append(donor)
        return redirect(url_for('donor_list'))
    return render_template('register.html')

@app.route('/donors', methods=['GET', 'POST'])
def donor_list():
    filtered_donors = donors
    if request.method == 'POST':
        blood_group = request.form['blood_group']
        location = request.form['location']

        filtered_donors = [
            donor for donor in donors
            if (donor['blood_group'] == blood_group or blood_group == "") and
               (donor['location'].lower() == location.lower() or location == "")
        ]

    return render_template('donors.html', donors=filtered_donors)

if __name__ == '__main__':
    app.run(debug=True)