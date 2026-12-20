#!/usr/bin/env python3
"""Read-only public-page SEO baseline. Python 3 standard library only."""
import argparse, json, urllib.request, urllib.error, urllib.parse, datetime, time
from html.parser import HTMLParser
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta={}; self.canonical=[]; self.h1=0; self.title=''; self.in_title=False; self.images=0; self.missing_alt=0; self.schema=0
    def handle_starttag(self, tag, attrs):
        a={key: value or '' for key, value in attrs}
        if tag=='title': self.in_title=True
        if tag=='h1': self.h1+=1
        if tag=='meta': self.meta[(a.get('name') or a.get('property') or '').lower()]=a.get('content','')
        if tag=='link' and 'canonical' in a.get('rel','').lower().split(): self.canonical.append(a.get('href',''))
        if tag=='img':
            self.images+=1; self.missing_alt+=int('alt' not in a)
        if tag=='script' and a.get('type')=='application/ld+json': self.schema+=1
    def handle_endtag(self,tag):
        if tag=='title': self.in_title=False
    def handle_data(self,data):
        if self.in_title: self.title+=data
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'TGI-SEO-Audit/0.1'})
    with urllib.request.urlopen(req,timeout=15) as r:
        return r.status,r.geturl(),r.headers,r.read(2000001)
def audit(url):
    out={'url':url,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        status,final,headers,body=fetch(url)
        out.update(status=status,final_url=final)
        if len(body)>2000000 or 'html' not in headers.get('Content-Type','').lower():
            out['state']='not_analyzed'; return out
        try:
            html=body.decode(headers.get_content_charset() or 'utf-8',errors='replace')
        except LookupError:
            html=body.decode('utf-8',errors='replace')
            out['encoding_fallback']='utf-8'
        p=Page(); p.feed(html); p.close()
        out.update(state='analyzed',title=p.title.strip(),description=p.meta.get('description'),canonical=p.canonical,h1_count=p.h1,images=p.images,missing_alt=p.missing_alt,jsonld_blocks=p.schema,robots=p.meta.get('robots'),x_robots_tag=headers.get('X-Robots-Tag'))
        out['review_flags']=[k for k,v in {'missing_title':not p.title.strip(),'missing_description':not p.meta.get('description'),'canonical_count_not_one':len(p.canonical)!=1,'h1_count_not_one':p.h1!=1,'missing_image_alt':p.missing_alt>0,'noindex_signal':'noindex' in (p.meta.get('robots','')+' '+headers.get('X-Robots-Tag','')).lower()}.items() if v]
    except urllib.error.HTTPError as e:
        out.update(state='unavailable',status=e.code,final_url=e.geturl(),error=str(e))
    except (OSError,ValueError) as e:
        out.update(state='unavailable',error=str(e))
    return out
def main():
    parser=argparse.ArgumentParser(); parser.add_argument('urls',nargs='+'); args=parser.parse_args()
    for url in args.urls:
        if urllib.parse.urlsplit(url).scheme!='https' or not urllib.parse.urlsplit(url).hostname: parser.error('HTTPS URLs required')
    results=[]
    for url in args.urls:
        results.append(audit(url)); time.sleep(1)
    print(json.dumps({'pages':results,'search_metrics':None,'limitations':['Raw HTML only; no browser rendering','No Search Console or ranking data','Review flags are not ranking guarantees']},indent=2))
if __name__=='__main__': main()
