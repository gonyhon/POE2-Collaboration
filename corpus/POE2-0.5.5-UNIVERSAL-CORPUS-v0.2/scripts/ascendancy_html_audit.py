"""검증 전용 HTMLParser: 생산 Document와 별도로 위치·텍스트·포함 관계를 계산."""
from html.parser import HTMLParser
import re

class AuditHTML(HTMLParser):
    VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
    def __init__(self,source):
        super().__init__(convert_charrefs=True)
        self.source=source;self.rows=[];self.stack=[];self.lines=[0]+[m.end() for m in re.finditer('\n',source)]
        self.feed(source);self.close()
        for i in self.stack:self.rows[i]['end']=len(source)
    def position(self):
        line,col=self.getpos();return self.lines[line-1]+col
    def handle_starttag(self,tag,attrs):
        i=len(self.rows);start=self.position();parent=self.stack[-1] if self.stack else None
        self.rows.append(dict(tag=tag,attrs=dict(attrs),start=start,end=start+len(self.get_starttag_text()),text='',parent=parent,children=[]))
        if parent is not None:self.rows[parent]['children'].append(i)
        if tag not in self.VOID:self.stack.append(i)
    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in self.VOID:self.stack.pop()
    def handle_endtag(self,tag):
        for j in range(len(self.stack)-1,-1,-1):
            if self.rows[self.stack[j]]['tag']==tag:
                end=self.source.find('>',self.position())+1
                for i in self.stack[j:]:self.rows[i]['end']=end
                del self.stack[j:];break
    def handle_data(self,text):
        for i in self.stack:self.rows[i]['text']+=text
    def select(self,cls):return [r for r in self.rows if cls in r['attrs'].get('class','').split()]
