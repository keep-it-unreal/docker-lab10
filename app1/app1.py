from flask import Flask, render_template

# Общий шаблон смонтирован в /storage.
app = Flask(__name__, template_folder='/storage')


# Страница должна открываться по https://localhost без дополнительного пути.
@app.route('/')
def hello_world():
    return render_template('index.html', source_app='app1')


if __name__ == '__main__':
   app.run(debug=True, host='0.0.0.0', port=8080)
