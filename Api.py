from flask import Flask, jsonify 
from database import fetch_all

app = Flask (__name__)
@app.route('/news',methods=['GET'] )
def get_news():
    news = fetch_all()
    return jsonify(news)


if __name__ == "__main__":
    app.run(debug=True)
