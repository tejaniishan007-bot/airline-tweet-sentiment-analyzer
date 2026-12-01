import streamlit as st, joblib, nltk
import pandas as pd
from nltk.sentiment import SentimentIntensityAnalyzer
from nlp_utils import clean_text, heuristic_sentiment

st.set_page_config(page_title='Airline Tweet Sentiment Analyzer',page_icon='✈️')
st.title('✈️ Airline Tweet Sentiment Analyzer')
st.sidebar.title('About')
st.sidebar.write('Sentiment classification of airline tweets using heuristic rules, VADER or a trained TF-IDF model.')
st.sidebar.write('Dataset: Twitter US Airline Sentiment (CrowdFlower/Kaggle).')
@st.cache_resource
def load_resources():
    for resource in ['vader_lexicon','punkt','punkt_tab','averaged_perceptron_tagger','averaged_perceptron_tagger_eng']:
        try: nltk.download(resource,quiet=True)
        except Exception: pass
    return joblib.load('sentiment_model.joblib'),SentimentIntensityAnalyzer()
model,vader=load_resources()
examples=['The crew was amazing and the flight was great!','My flight is delayed again and customer service was awful.','I am not happy with this airline.']
text=st.text_area('Enter a tweet',height=140,placeholder='Type a tweet about an airline...')
cols=st.columns(3)
for i,ex in enumerate(examples):
    if cols[i].button(f'Example {i+1}',key=f'ex{i}'):
        st.session_state.tweet_example=ex
if 'tweet_example' in st.session_state and not text:
    text=st.session_state.tweet_example
approach=st.selectbox('Approach',['ML model','Heuristic','VADER'])
if st.button('Predict',type='primary'):
    if not text.strip(): st.warning('Please enter a tweet.')
    else:
        if len(text)>500:
            st.info('Input was truncated to 500 characters.')
            text=text[:500]
        cleaned=clean_text(text)
        if not cleaned: st.warning('Input became empty after cleaning. Try text words instead of only symbols or URLs.')
        else:
            st.write('**Cleaned text:**',cleaned)
            if approach=='Heuristic': label,pos,neg=heuristic_sentiment(text); st.write('Lexicon counts — positive:',pos,'negative:',neg)
            elif approach=='VADER':
                score=vader.polarity_scores(text)['compound']; label='positive' if score>=.05 else 'negative' if score<=-.05 else 'neutral'; st.write('VADER compound score:',score)
            else:
                label=model.predict([cleaned])[0]
                if hasattr(model,'predict_proba'):
                    probs=model.predict_proba([cleaned])[0]; st.bar_chart(pd.DataFrame({'probability':probs},index=model.classes_))
            if label=='positive': st.success(f'Predicted sentiment: {label}')
            elif label=='negative': st.error(f'Predicted sentiment: {label}')
            else: st.warning(f'Predicted sentiment: {label}')
            with st.expander('POS tags'):
                try:
                    tokens=nltk.word_tokenize(cleaned)
                    try: tags=nltk.pos_tag(tokens)
                    except LookupError:
                        nltk.download('averaged_perceptron_tagger_eng',quiet=True); tags=nltk.pos_tag(tokens)
                    st.write(tags)
                except Exception as e: st.caption(f'POS tagging unavailable: {e}')
