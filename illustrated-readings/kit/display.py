"""Apply reading typography to a parsed slide in memory only."""
import re

def format_slide(slide):
    nodes=[]
    for block in slide:
        nodes.append((block,'text'))
        for child in block:
            nodes.extend([(child,'text'),(child,'tail')])
    nodes=[(e,k) for e,k in nodes if getattr(e,k)]
    e,k=nodes[0]
    setattr(e,k,re.sub(r'^\s*\[…\]\s*','',getattr(e,k)))
    e,k=nodes[-1]
    setattr(e,k,re.sub(r"""\s*\[…\](?=[”’"']*$)""",'',getattr(e,k)))
    capitalized=False
    for e,k in nodes:
        v=getattr(e,k).replace('[Revised Version] ', '')
        v=re.sub(r'\s*\[…\]',lambda m:' …' if v[:m.start()].endswith(',') else '…',v)
        if not capitalized:
            for i,c in enumerate(v):
                if c.isalpha():
                    v=v[:i]+c.upper()+v[i+1:]
                    capitalized=True
                    break
        setattr(e,k,v)
