import requests;
import xmltodict;
import multiprocessing;
import sqlite3
import sys;
import time;
from datetime import datetime,timedelta;

def CREATE_NEWS_DB():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully!");
    conn.execute('''CREATE TABLE NEWS
             (ID TEXT PRIMARY KEY     NOT NULL,
             HEADLINE           TEXT    NOT NULL,
             IMG            TEXT,
             PAPER        TEXT,
             DATE         TEXT,
             NEWSLINK     TEXT,
             LIKE            TEXT,
             COMMENT        TEXT,
             VIEW         TEXT,
             SCORE            TEXT
             );''')
    print("Table created successfully");
    conn.close()


def CREATE_BLOG_DB():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully!");
    conn.execute('''CREATE TABLE BLOG
             (ID TEXT PRIMARY KEY     NOT NULL,
             AUTHOR           TEXT    NOT NULL,
             HEADLINE     TEXT,
             CONTENT     TEXT,
             NEWS     TEXT,
             TAGS     TEXT,
             DATE         TEXT,
             LIKE            TEXT,
             COMMENT        TEXT,
             VIEW         TEXT,
             SCORE            TEXT
             );''')
    print("Table created successfully");
    conn.close()
#CREATE_BLOG_DB();
#sys.exit();

def INSERT_DB(li):
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    query = "select * from NEWS;";
    cursor = conn.execute(query);
    dbli_h = [];
    dbli_id = [];
    for i in cursor:
        dbli_h.append(i[1][1:-1]);
        dbli_id.append(i[0][1:-1]);
    print("DB length",len(dbli_h))
    for i in li:
        if((i[1] not in dbli_h) and (i[0] not in dbli_id)):
            try:
                print("new Record",i);
                query = "INSERT INTO NEWS (ID,HEADLINE,IMG,PAPER,DATE,NEWSLINK,LIKE,COMMENT,VIEW,SCORE) \
                  VALUES ('''"+i[0]+"''', '''"+i[1].replace("'","")+"''', '''"+i[2]+"''', '''"+i[3]+"''', '''"+datetime.strftime(datetime.strptime(i[4], '%a, %d %b %Y %H:%M:%S GMT'),"%Y-%m-%d %H:%M:%S")+"''', '''"+i[5]+"''', '''@#@''', '''@#@''', '''@#@''', 0 )";
                conn.execute(query);
                conn.commit()
                dbli_h.append(i[1][1:-1]);
                dbli_id.append(i[0][1:-1]);
            except Exception as e:
                print(e,"hihihi",query)

    print("Records created successfully");
    conn.close()


def DELETE_DB():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully");
    oldTime = (datetime.strftime(datetime.now() - timedelta(days=7), "'%Y-%m-%d %H:%M:%S'"))
    query = "DELETE from NEWS where DATE >= "+oldTime+"; ";
    cursor = conn.execute(query);
    conn.commit()
    for i in cursor:
        print(i)

def DELETE_BLOG():
    conn = sqlite3.connect('news.db')
    print("Opened database successfully to DELETE OLD BLOG");
    oldTime = (datetime.strftime(datetime.now() - timedelta(days=7), "'%Y-%m-%d %H:%M:%S'"))
    print(oldTime);
    query = "DELETE from BLOG where DATE >= "+oldTime+"; ";
    print(query)
    cursor = conn.execute(query);
    conn.commit()
    for i in cursor:
        print(i)


def task(result,not_included,i):
        temp_li = [];
        temp_li.append(i["guid"]["#text"]);
        temp_li.append(i["title"]);
        headers = {'User-Agent': 'Chrome/39.0.2171.95 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Safari/537.36'}

        try:
            res = requests.get(i["link"],headers=headers,timeout=20).text;
        except:
            return;
        if('twitter:image' in res):
            ind = res.index('twitter:image')+len('twitter:image')+1;
            http_start = res.index('http',ind)
            temp_li.append(res[ http_start:res.index('"',http_start)]);
        elif('og:image' in res):
            ind = res.index('og:image')+len('og:image')+1;
            http_start = res.index('http',ind)
            temp_li.append(res[ http_start:res.index('"',http_start)]);
        else:
            not_included.append(i["link"])
            return;
        temp_li.append(i["source"]["#text"]);
        temp_li.append(i["pubDate"]);
        temp_li.append(i["link"])
        result.append(temp_li);
def fetch_news(url):
    thdli = [];
    res = requests.get(url)
    dic = xmltodict.parse(res.text);
    newslist = dic['rss']['channel']['item'];
    manager = multiprocessing.Manager()
    result = manager.list();
    not_included = [];
    for i in newslist:
        thd = multiprocessing.Process(target=task, args=[result,not_included,i]);
        thdli.append(thd);
        thd.start();
    for thd in thdli:
        thd.join();
    INSERT_DB(result);
    return result;

#print(len(fetch_news("https://news.google.com/rss/search?q=*&hl=en-IN&gl=IN&ceid=IN:en")));



if __name__ == '__main__':
    while(True):
        try:
            fetch_news("https://news.google.com/rss/search?q=*%20when%3A1h&hl=en-IN&gl=IN&ceid=IN:en");
            fetch_news("https://news.google.com/rss/search?q=india%20when%3A1h&hl=en-IN&gl=IN&ceid=IN:en");
            #DELETE_DB();
            #DELETE_BLOG();
        except:
            pass;
        time.sleep(60)
