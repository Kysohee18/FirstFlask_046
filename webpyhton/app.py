from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)

app.secret_key = 'kunci_rahasia_bebas_aja'


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        nama_input = request.form.get('data_input')
        
        if nama_input:
        
            flash(f"Berhasil Login! Selamat datang, {nama_input}.")
     
            return redirect(url_for('home'))

            
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)