from flask import Flask, render_template

# Общий шаблон смонтирован в /storage.
app = Flask(__name__, template_folder='/storage')


# Корневой маршрут соответствует адресу из задания.
@app.route('/')
def hello_world():
    # Передаём имя второго приложения для отображения в приветствии.
    return render_template('index.html', source_app='app2')


if __name__ == '__main__':
   # Порт совпадает с upstream nginx и доступен пользователю www.
   app.run(debug=True, host='0.0.0.0', port=8080)
