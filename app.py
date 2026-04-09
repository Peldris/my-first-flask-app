from flask import Flask,render_template,request
app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello World!'

@app.route('/hi',methods=['GET','POST'])
def say_hi():
    if request.method == 'POST':
        name = request.form.get('name')
        return render_template('hi.html',name=name)
    return render_template('form.html')

if __name__ == '__main__':
    app.run()