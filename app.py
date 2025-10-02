from flask import Flask, render_template, request

app = Flask(__name__)

# Home route
@app.route('/', methods=['GET', 'POST'])
def index():
    table = None
    number = None
    if request.method == 'POST':
        try:
            number = int(request.form['number'])
            table = [number * i for i in range(1, 11)]  # Multiplication table 1 to 10
        except ValueError:
            table = None
    return render_template('index.html', table=table, number=number)

if __name__ == '__main__':
    app.run(debug=True)
