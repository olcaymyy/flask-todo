from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
TODOS = []

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        todo = request.form.get('todo','').strip()
        if todo:
            TODOS.append(todo)
        return redirect(url_for('index'))
    return render_template('index.html', todos=TODOS)

if __name__ == '__main__':
    app.run(debug=True)
