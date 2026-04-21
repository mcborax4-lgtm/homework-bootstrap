from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/catalog')
def catalog():
    return render_template('catalog.html')

@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    if request.method == 'POST':
        print("\n===== Получены данные из POST-запроса =====")
        print(f"Имя: {request.form.get('name')}")
        print(f"Email: {request.form.get('email')}")
        print(f"Сообщение: {request.form.get('message')}")
        print("==========================================\n")
    return render_template('contacts.html')

if __name__ == '__main__':
    app.run(debug=True)
