import re

def clean_text(s):
    if s is None: return ''
    s=str(s).lower()
    s=re.sub(r'https?://\S+|www\.\S+',' ',s)
    s=re.sub(r'@\w+',' ',s)
    s=re.sub(r'#(\w+)',r'\1',s)
    s=re.sub(r'\d+',' ',s)
    s=re.sub(r'[^a-z\s]',' ',s)
    return re.sub(r'\s+',' ',s).strip()

positive_words=set('great excellent amazing awesome good wonderful best love loved lovely happy helpful friendly thanks thank thankyou perfect fantastic nice smooth easy enjoyable appreciate pleased comfortable brilliant terrific'.split())
negative_words=set('bad terrible awful worst hate hated angry delayed delay late cancel cancelled cancellation lost missing rude poor horrible frustrating disappointed unhappy broken issue problem refund baggage luggage wait waiting stuck crowded expensive'.split())

def heuristic_sentiment(text):
    toks=clean_text(text).split(); pos=neg=0
    for i,w in enumerate(toks):
        polarity=1 if w in positive_words else -1 if w in negative_words else 0
        if polarity and any(t in {'not','no','never'} for t in toks[max(0,i-2):i]): polarity*=-1
        pos+=polarity>0; neg+=polarity<0
    label='positive' if pos>neg else 'negative' if neg>pos else 'neutral'
    return label,pos,neg
