import subprocess;
from datetime import datetime;
from flask import Flask,current_app,request,render_template,redirect,session
from readData import *;
from flask_sqlalchemy import SQLAlchemy;
import os;
from Fetch_news import fetch_news;
from werkzeug.utils import secure_filename

app = Flask(__name__);
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///users.db";
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False;
app.config["SECRET_KEY"]="I_am_fucked"

db = SQLAlchemy(app);
class users(db.Model):
    id = db.Column(db.Integer, primary_key=True);
    username = db.Column(db.String(100),nullable=False);
    password = db.Column(db.String(100),nullable=False);
    dp_name = db.Column(db.String(100), nullable=True);
    city = db.Column(db.String(100),nullable=False);
    state = db.Column(db.String(100),nullable=False);
    country = db.Column(db.String(100),nullable=False);
    interests = db.Column(db.String(100),nullable=False);
    def __repr__(self):
        print(f"\n{self.id}-{self.username}-{self.password}-{self.dp_name}-{self.city}-{self.state}-{self.country}-{self.interests}\n");



@app.route("/", methods=["POST","GET"])
def index():
    if("session" not in session):
        print("Not Login");
        return redirect("/login");
    else:
        print("Already Logged in");
        return redirect("/home");


@app.route('/signup',methods=['POST','GET'])
def signup():
    if(request.method == 'POST'):
        username = request.form["username"];
        user_obj_all = users.query.filter_by(username=username);

        if( user_obj_all.count()==0 ):
            password = request.form["password"];
            dp = request.files["dp"]
            dp_name = secure_filename(dp.filename);
            dp.save("static/"+dp_name);
            city = request.form["city"];
            state = request.form["state"];
            country = request.form["country"];
            interests = request.form["paper"];
            user_obj = users(username=username,password=password,dp_name=dp_name,city=city,state=state,country=country,interests=interests);
            db.session.add(user_obj);
            db.session.commit();
            session["msg"]="Congrats!! signup was Successful"
            return redirect("/login");
        else:
            session["msg"]="User Already Present"
            return render_template("signup.html");    
    else:
        return render_template("signup.html");

@app.route("/login",methods=["POST", "GET"])
def login():
    if(request.method == "POST"):

        con = open("flag.txt","r").read()
        if("0" in con):
            #os.system("python Fetch_newsToDb.py &");
            print("python Fetch_newsToDb.py &");
            with open("flag.txt","w") as f:
                f.write("1");

        username = request.form["username"];
        password = request.form["password"];
        print("username","password");
        user_obj_all = users.query.filter_by(username=username,password=password);
        if( user_obj_all.count()==0 ):
            print("No such user!");
            session["msg"]="invalid_credentials"
            return render_template("login.html");
        else:
            user_obj = user_obj_all[0];
            session["NewsCount"] = 7;
            session["session"] = os.urandom(16);
            session["username"] = username;
            session["password"] = password;
            session["dp_name"] = user_obj.dp_name;
            session["city"] = user_obj.city;
            session["state"] = user_obj.state;
            session["country"] = user_obj.country;
            session["interests"] = user_obj.interests;
            print("session -> ",session["session"]);
            return redirect("/home");
    else:
        return render_template("login.html");


@app.route("/blog",methods=["GET"])
def blog():
    if("session" in session):
        bloglist = SELECT_BLOG_DB();
        trendingBlogList = TRENDING_BLOG_NEWS();
        return render_template("homeBlog.html",bloglist=bloglist,trendingBlogList=trendingBlogList);
    else:
        return redirect("/login");


@app.route("/home",methods=["GET"])
def home():

    if("session" in session):
        newslist = SELECT_DB();
        trendingList = TRENDING_NEWS();
        return render_template("home.html",newslist=newslist,trendingList=trendingList);
    else:
        return redirect("/login");

@app.route("/likeBlog",methods=["POST"])
def likeBlog():
    if("session" in session):
        user = request.json["user"]
        id = request.json["id"][:-1];
        mode = request.json["mode"];
        print("likeBlog",user,id,mode)
        UPDATE_DB_LIKE_DISLIKE_BLOG(mode,id, user);
        UPDATE_VIEW_BLOG(id, user);
        return redirect("/login");
    else:
        return redirect("/login");


@app.route("/like",methods=["POST"])
def like():
    if("session" in session):
        user = request.json["user"]
        id = request.json["id"][:-1];
        mode = request.json["mode"];
        print(user,id,mode)
        UPDATE_DB_LIKE_DISLIKE(mode,id, user);
        UPDATE_VIEW(id, user);
        return redirect("/login");
    else:
        return redirect("/login");


@app.route("/situation",methods=["POST"])
def situation():
    if("session" in session):
        USER = session["username"];
        ID = USER+datetime.strftime(datetime.now(), "%Y-%m-%d%H:%M:%S");
        HEADLINE = request.json["HEADLINE"].replace("\n","").replace("  "," ");
        print(USER,ID,HEADLINE)
        WriteSituation(ID, HEADLINE, "Situation", USER, "Situation");
        return redirect("/login");
    else:
        return redirect("/login");

@app.route("/view",methods=["POST"])
def view():
    if("session" in session):
        USER = session["username"];
        ID = request.json["id"];
        UPDATE_VIEW(ID, USER);
        print("UPDATE",ID,USER)
        return redirect("/login");
    else:
        return redirect("/login");


@app.route("/writeBlog",methods=["POST"])
def writeBlog():
    if("session" in session):
        USER = session["username"];
        ID = USER+datetime.strftime(datetime.now(), "%Y-%m-%d%H:%M:%S");
        headline = request.json["headline"].replace("\n","").replace("  "," ");
        content = request.json["content"].replace("\n","").replace("  "," ");
        tags = request.json["tags"].replace("\n","").replace("  "," ");
        newsid = request.json["newsid"].replace("\n","").replace("  "," ");
        print("BLOGS",ID, USER, headline, content, newsid, tags)
        if(content != ""):
            print(USER,ID,content)
            UPDATE_VIEW(ID, USER);
            INSERT_BLOG_DB([[ID, USER, headline, content, newsid, tags]]);
        return redirect("/login");
    else:
        return redirect("/login");


@app.route("/commentBlog",methods=["POST"])
def commentBlog():
    if("session" in session):
        USER = session["username"];
        ID = request.json["id"];
        COMMENT = request.json["comment"].replace("\n","").replace("  "," ");
        if(COMMENT != ""):
            print(USER,ID,COMMENT)
            WriteCommentBlog(ID, USER, COMMENT);
            UPDATE_VIEW_BLOG(ID, USER);
            return redirect("/login");
        return redirect("/login");
    else:
        return redirect("/login");



@app.route("/comment",methods=["POST"])
def comment():
    if("session" in session):
        USER = session["username"];
        ID = request.json["id"];
        COMMENT = request.json["comment"].replace("\n","").replace("  "," ");
        if(COMMENT != ""):
            print(USER,ID,COMMENT)
            WriteComment(ID, USER, COMMENT);
            UPDATE_VIEW(ID, USER);
            return redirect("/login");
        return redirect("/login");
    else:
        return redirect("/login");

@app.route("/search",methods=["POST"])
def search():
    if("session" in session):
        searchcon = " ".join(request.form["search"].split(","));
        hr = datetime.now().hour
        newslist = fetch_news("https://news.google.com/rss/search?q="+searchcon+"&hl=en-IN&gl=IN&ceid=IN:en")
        print("https://news.google.com/rss/search?q="+searchcon+"&hl=en-IN&gl=IN&ceid=IN:en")
        return render_template("home.html",hr=hr,newslist=newslist);
    else:
        return redirect("/login");

@app.route("/about",methods=["GET"])
def about():
    if("session" in session):
        return render_template("about.html");
    else:
        return redirect("/login");

@app.route("/logout",methods=["GET"])
def logout():
    session.clear();
    session["msg"]="Logout Successfully!!"
    return redirect("/login");

if(__name__=="__main__"):
    print("START");
    print("END");
    #subprocess.Popen(["python", "Fetch_newsToDb.py"])
    app.run(debug=True,host="127.0.0.1",port="7000");