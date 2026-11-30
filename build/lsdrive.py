import sys,re,urllib.request,html
def ls(fid):
    h=urllib.request.urlopen(f"https://drive.google.com/embeddedfolderview?id={fid}",timeout=30).read().decode()
    out=[]
    for m in re.finditer(r'<a href="([^"]+)"[^>]*>.*?<div class="flip-entry-title">(.*?)</div>',h,re.S):
        url,name=m.group(1),html.unescape(m.group(2))
        i=re.search(r'/(?:d|folders)/([\w-]+)',url) or re.search(r'id=([\w-]+)',url)
        out.append(('F' if 'folders' in url else '-', i.group(1) if i else url, name))
    return out
if __name__=='__main__':
    for t,i,n in ls(sys.argv[1]): print(t,i,n)
