import requests;
import xmltodict;
import multiprocessing;
import threading;

def task(result,not_included,i):
        temp_li = [];
        temp_li.append(i["source"]["#text"]);
        temp_li.append(i["pubDate"]);
        temp_li.append(i["title"]);
        temp_li.append(i["link"])
        headers = {'User-Agent': 'Chrome/39.0.2171.95 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Safari/537.36'}
        try:
            res = requests.get(i["link"],headers=headers,timeout=20).text;
        except:
            return;
        if('twitter:image' in res):
            ind = res.index('twitter:image')+len('twitter:image')+1;
            http_start = res.index('http',ind)
            print(res[ http_start:res.index('"',http_start)])
            temp_li.append(res[ http_start:res.index('"',http_start)]);
            result.append(temp_li);
        elif('og:image' in res):
            ind = res.index('og:image')+len('og:image')+1;
            http_start = res.index('http',ind)
            print(res[ http_start:res.index('"',http_start)])
            temp_li.append(res[ http_start:res.index('"',http_start)]);
            result.append(temp_li);
        else:
            not_included.append(i["link"])
            return;
def fetch_news(url):
    thdli = [];
    res = requests.get(url)
    dic = xmltodict.parse(res.text);
    newslist = dic['rss']['channel']['item'];
    manager = multiprocessing.Manager()
    result = manager.list();
    not_included = [];
    for i in newslist:
        #print(i);
        thd = multiprocessing.Process(target=task, args=[result,not_included,i]);
        thdli.append(thd);
        thd.start();
    for thd in thdli:
        thd.join();
    return result;

#print(len(fetch_news("https://news.google.com/rss/search?q=*&hl=en-IN&gl=IN&ceid=IN:en")));

if __name__ == '__main__':
    print(len(fetch_news("https://news.google.com/rss/search?q=*&hl=en-IN&gl=IN&ceid=IN:en")));
