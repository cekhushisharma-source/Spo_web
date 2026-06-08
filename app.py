from flask import Flask , render_template 

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        return "hello"
    
    return render_template("home.html")
      
if __name__== '__main__':
    app = create_app()
    app.run(debug=True, port= 5500)


