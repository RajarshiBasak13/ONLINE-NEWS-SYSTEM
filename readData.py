import requests;
import xmltodict;
import multiprocessing;
import sqlite3
import sys;
import time;
from datetime import datetime,timedelta;

def INSERT_BLOG_DB(li):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    for i in li:
            try:
                print("new BLOG",i);
                query = "INSERT INTO BLOG (ID,AUTHOR,HEADLINE,CONTENT,NEWS,TAGS,DATE,LIKE,COMMENT,VIEW,SCORE) \
                  VALUES ('''"+i[0]+"''', '''"+i[1].replace("'","")+"''', '''"+i[2]+"''', '''"+i[3]+"''', '''"+i[4]+"''', '''"+i[5]+"''', '''"+datetime.strftime(datetime.now(),"%Y-%m-%d %H:%M:%S")+"''', '''@#@''', '''@#@''', '''@#@''', 1 )";
                conn.execute(query);
                conn.commit()
            except Exception as e:
                print(e,"hihihi",query)
    print("BLOG created successfully");
    conn.close()

def WriteSituation(ID,HEADLINE,IMG,USER,NEWSLINK):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    try:
        query = "INSERT INTO NEWS (ID,HEADLINE,IMG,PAPER,DATE,NEWSLINK,LIKE,COMMENT,VIEW,SCORE) \
          VALUES ('''"+ID+"''', '''"+HEADLINE.replace("'","")+"''', '''"+IMG+"''', '''"+USER+"''', '''"+datetime.strftime(datetime.now(), "%Y-%m-%d %H:%M:%S")+"''', '''"+NEWSLINK+"''', '''@#@''', '''@#@''', '''@#@''', 1 )";
        print("new Record",query);
        conn.execute(query);
        conn.commit()
    except Exception as e:
        print(e,"hihihi",query)
    print("Records created successfully");
    conn.close()

def SELECT_DB():
    res = [];
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = "select * from NEWS ORDER BY DATE DESC;  ";
    cursor = conn.execute(query);
    for i in cursor:
        res.append([i1.replace("'","") for i1 in i])
    return res;

def SELECT_BLOG_DB():
    res = [];
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = "select BLOG.ID,BLOG.AUTHOR,BLOG.HEADLINE,BLOG.CONTENT,BLOG.NEWS,BLOG.TAGS,BLOG.DATE,BLOG.LIKE,BLOG.COMMENT,BLOG.VIEW,BLOG.SCORE,NEWS.HEADLINE,NEWS.IMG,NEWS.PAPER,NEWS.NEWSLINK from BLOG inner join NEWS where BLOG.NEWS=NEWS.ID;  ";
    cursor = conn.execute(query);
    for i in cursor:
        res.append([i1.replace("'","") for i1 in i])
    return res;
#print(SELECT_BLOG_DB())

def SELECT_DB1():
    res = [];
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = '''select * from BLOG; ''';
    cursor = conn.execute(query);
    for i in cursor:
        res.append(list(i))
        print(list(i))
    return res;

print(SELECT_DB1());

def DELETE_DB():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = "DELETE from BLOG; ";
    cursor = conn.execute(query);
    conn.commit()

#DELETE_DB()



def UPDATE_DB_LIKE_DISLIKE(mode,id,user):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    Like = "";
    print(mode,user)
    query = "select LIKE from NEWS where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    if(mode=="LIKE"):
        print("HI")
        for i in cursor:
            if(user + "@#@" not in i[0][1:-1]):
                UPDATE_SCORE("l", id);
                print(i[0][1:-1])
                Like = i[0][1:-1] + user + "@#@";
                print(Like)
                query = "UPDATE NEWS set LIKE='''"+Like+"''' where ID='''"+id+"'''; ";
    if(mode=="DISLIKE"):
        for i in cursor:
            UPDATE_SCORE("d", id);
            Like = i[0][1:-1].replace(user + "@#@","");
        print(Like)
        query = "UPDATE NEWS set LIKE='''"+Like+"''' where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit()
#UPDATE_DB_LIKE_DISLIKE("LIKE","CBMiZGh0dHBzOi8vd3d3LnRoZWF0bGFudGljLmNvbS9pZGVhcy9hcmNoaXZlLzIwMjIvMDYvZWxvbi1tdXNrLXR3aXR0ZXItdGFrZW92ZXItbWFyay16dWNrZXJiZXJnLzY2MTIxOS_SAQA","raja");

def UPDATE_VIEW(id,user):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    VIEW = "";
    print("VIEW",user)
    query = "select VIEW from NEWS where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        if(user + "@#@" not in i[0][1:-1]):
            UPDATE_SCORE("v", id);
            print(i[0][1:-1])
            VIEW = i[0][1:-1] + user + "@#@";
            print(VIEW)
            query = "UPDATE NEWS set VIEW='''"+VIEW+"''' where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit();





def UPDATE_DB_LIKE_DISLIKE_BLOG(mode,id,user):
    conn = sqlite3.connect('news.db')
    Like = "";
    print(mode,user)
    query = "select LIKE from BLOG where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    if(mode=="LIKE"):
        print("HI32")
        for i in cursor:
            print(i);
            if(user + "@#@" not in i[0][1:-1]):
                UPDATE_SCORE_BLOG("l", id);
                print(i[0][1:-1])
                Like = i[0][1:-1] + user + "@#@";
                print(Like)
                query = "UPDATE BLOG set LIKE='''"+Like+"''' where ID='''"+id+"'''; ";
    if(mode=="DISLIKE"):
        for i in cursor:
            UPDATE_SCORE_BLOG("d", id);
            Like = i[0][1:-1].replace(user + "@#@","");
        print(Like)
        query = "UPDATE BLOG set LIKE='''"+Like+"''' where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit()
#UPDATE_DB_LIKE_DISLIKE("LIKE","CBMiZGh0dHBzOi8vd3d3LnRoZWF0bGFudGljLmNvbS9pZGVhcy9hcmNoaXZlLzIwMjIvMDYvZWxvbi1tdXNrLXR3aXR0ZXItdGFrZW92ZXItbWFyay16dWNrZXJiZXJnLzY2MTIxOS_SAQA","raja");

def UPDATE_VIEW_BLOG(id,user):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    VIEW = "";
    print("VIEW",user)
    query = "select VIEW from BLOG where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        if(user + "@#@" not in i[0][1:-1]):
            UPDATE_SCORE_BLOG("v", id);
            print(i[0][1:-1])
            VIEW = i[0][1:-1] + user + "@#@";
            print(VIEW)
            query = "UPDATE BLOG set VIEW='''"+VIEW+"''' where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit();

















def TRENDING_NEWS():
    conn = sqlite3.connect('news.db')
    result = [];
    query = "select ID,HEADLINE,IMG,PAPER,DATE,NEWSLINK,LIKE,COMMENT,VIEW from NEWS ORDER BY cast(SCORE as integer) DESC,DATE DESC ;";
    cursor = conn.execute(query);
    for i in cursor:
        result.append(i);
    return result
#print(TRENDING_NEWS());


def TRENDING_BLOG_NEWS():
    conn = sqlite3.connect('news.db')
    result = [];
    query = "select BLOG.ID,BLOG.AUTHOR,BLOG.HEADLINE,BLOG.CONTENT,BLOG.NEWS,BLOG.TAGS,BLOG.DATE,BLOG.LIKE,BLOG.COMMENT,BLOG.VIEW,BLOG.SCORE,NEWS.HEADLINE,NEWS.IMG,NEWS.PAPER,NEWS.NEWSLINK from BLOG inner join NEWS where BLOG.NEWS=NEWS.ID  ORDER BY cast(BLOG.SCORE as integer) DESC,BLOG.DATE DESC ;";
    cursor = conn.execute(query);
    for i in cursor:
        #id,headline,content,img,user,paper,date,newslink,like,comment,view
        result.append(i);
    return result
#print(TRENDING_BLOG_NEWS());


def UPDATE_SCORE(mode,id):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    SCORE = 0;
    print("SCORE",id)
    query = "select SCORE from NEWS where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        if(mode=="v"):
            SCORE = int(i[0]) +1
            print("v",SCORE);
        if(mode=="c"):
            SCORE = int(i[0])+100;
            print("c",SCORE);
        if(mode=="l"):
            SCORE = int(i[0]) +10;
            print("l",SCORE);
        if(mode=="d"):
            SCORE = int(i[0]) -10;
            print("l",SCORE);
        query = "UPDATE NEWS set SCORE="+str(SCORE)+" where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit();
#UPDATE_SCORE("c","CBMibWh0dHBzOi8vd3d3LnJldXRlcnMuY29tL2J1c2luZXNzL2VuZXJneS9rcmVtbGluLXNheXMtbm8tbW9yZS1nYXMtY3V0cy1ldXJvcGVhbi1jdXN0b21lcnMtZXhwZWN0ZWQtMjAyMi0wNi0wOS_SAQA")




def UPDATE_SCORE_BLOG(mode,id):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    SCORE = 0;
    print("SCORE",id)
    query = "select SCORE from BLOG where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        if(mode=="v"):
            SCORE = int(i[0]) +1
            print("v",SCORE);
        if(mode=="c"):
            SCORE = int(i[0])+100;
            print("c",SCORE);
        if(mode=="l"):
            SCORE = int(i[0]) +10;
            print("l",SCORE);
        if(mode=="d"):
            SCORE = int(i[0]) -10;
            print("l",SCORE);
        query = "UPDATE BLOG set SCORE="+str(SCORE)+" where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    conn.commit();
#UPDATE_SCORE("c","CBMibWh0dHBzOi8vd3d3LnJldXRlcnMuY29tL2J1c2luZXNzL2VuZXJneS9rcmVtbGluLXNheXMtbm8tbW9yZS1nYXMtY3V0cy1ldXJvcGVhbi1jdXN0b21lcnMtZXhwZWN0ZWQtMjAyMi0wNi0wOS_SAQA")





def WriteCommentBlog(id,user,comment):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    Like = "";
    print(id,user,comment)
    query = "select COMMENT from BLOG where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        UPDATE_SCORE("c", id);
        Comment = i[0][1:-1] + user + ":"+comment+"@#@";
        print(Comment)
        query = "UPDATE BLOG set COMMENT='''" + Comment + "''' where ID='''" + id + "'''; ";
        cursor = conn.execute(query);
        conn.commit()




def WriteComment(id,user,comment):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    Like = "";
    print(id,user,comment)
    query = "select COMMENT from NEWS where ID='''"+id+"'''; ";
    cursor = conn.execute(query);
    for i in cursor:
        UPDATE_SCORE("c", id);
        Comment = i[0][1:-1] + user + ":"+comment+"@#@";
        print(Comment)
        query = "UPDATE NEWS set COMMENT='''" + Comment + "''' where ID='''" + id + "'''; ";
        cursor = conn.execute(query);
        conn.commit()

def UPDATE_DB1():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = "UPDATE BLOG set LIKE='''@#@''',COMMENT='''@#@''',VIEW='''@#@''',SCORE=1; ";
    cursor = conn.execute(query);
    conn.commit()
#UPDATE_DB1();
#UPDATE_DB("CBMiU2h0dHBzOi8vbHUudXNlbWJhc3N5Lmdvdi91LXMtcmVsZWFzZXMtdGhlLTIwMjEtbHV4ZW1ib3VyZy1yZWxpZ2lvdXMtZnJlZWRvbS1yZXBvcnQv0gEA","raja1");