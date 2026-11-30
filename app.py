from flask import Flask

app = Flask(__name__)

name = "Сабадаш Анастасія"
n = 5


def calc_sum(count):
    return count * (count + 1)


@app.route("/")
def home():
    return f"{name} — сума перших {n} членів прогресії (2, 4, 6...): {calc_sum(n)}"


if __name__ == "__main__":
    print(name)
    app.run(host="0.0.0.0", port=5000)