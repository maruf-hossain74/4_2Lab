import re
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . feature_extraction . text import CountVectorizer , TfidfVectorizer
pd . set_option ( " display . width " , 110)
pd . set_option ( " display . max_columns " , 12)
sms = [
( " ham " , " Hey , are we still meeting for lunch today ? " ) ,
( " spam " , " WINNER !! You have won a FREE prize of $1000 . Call 09061701461 now ! " ) ,
( " ham " , " I ' ll call you when I reach home . " ) ,
( " spam " , " URGENT ! Your mobile number has been selected . Claim your reward at www . win
- now . com " ) ,
( " ham " , " Can you send me the lab report file ? " ) ,
( " spam " , " Congratulations ! FREE entry to win a new iPhone . Text WIN to 80086 " ) ,
( " ham " , " Ok , see you in class tomorrow . " ) ,
( " spam " , " You have been awarded a $500 gift card . Reply YES to claim . T & C apply " ) ,
( " ham " , " Mom said dinner is ready , come fast . " ) ,
( " spam " , " Limited offer !!! Get 50% cash back . Call 0800 -123 -456 today " ) ,
( " ham " , " Thanks for helping me with the assignment . " ) ,
( " spam " , " FREE ringtones ! Text TONE to 87021 now . Only $2 per week " ) ,
]
df = pd . DataFrame ( sms , columns =[ " label " , " text " ])
# ---------- 1. Hand - crafted ( meta ) features ----------
spam_words = [ " free " , " win " , " winner " , " prize " , " claim " , " urgent " , " call " ,
" offer " , " cash " , " reward " ]
df [ " char_len " ] = df [ " text " ]. str . len ()
df [ " word_count " ] = df [ " text " ]. str . split () . str . len ()
df [ " digit_count " ] = df [ " text " ]. str . count ( r " \ d " )
df [ " upper_ratio " ] = df [ " text " ]. apply (
lambda t : sum ( c . isupper () for c in t ) / max (1 , sum ( c . isalpha () for c in t ) ) )
df [ " exclaim " ] = df [ " text " ]. str . count ( " ! " )
df [ " has_url " ] = df [ " text " ]. str . contains ( r " www \.| http " , regex = True ) . astype ( int )
df [ " has_money " ] = df [ " text " ]. str . contains ( r " [ $ ¿ ]|\ bcash \ b " , case = False ) . astype ( int )
df [ " spam_kw " ] = df [ " text " ]. str . lower () . apply (
lambda t : sum ( w in re . findall ( r " [a - z ]+ " , t ) for w in spam_words ) )
feat_cols = [ " char_len " , " word_count " , " digit_count " , " upper_ratio " ,
" exclaim " , " has_url " , " has_money " , " spam_kw " ]
print ( " Engineered features ( first 6 messages ) : " )
print ( df [[ " label " ] + feat_cols ]. head (6) . round (2) )
print ( " \ nMean of each feature by class : " )
print ( df . groupby ( " label " ) [ feat_cols ]. mean () . round (2) )
# ---------- 2. Text cleaning ----------
def clean ( t ) :
t = t . lower ()
t = re . sub ( r " \ d + " , " num " , t ) # replace numbers
t = re . sub ( r " [^ a - z \ s ] " , " " , t ) # drop punctuation
return re . sub ( r " \ s + " , " " , t ) . strip ()
df [ " clean " ] = df [ " text " ]. apply ( clean )
print ( " \ nCleaned example : " , df . loc [1 , " clean " ])
# ---------- 3. Bag - of - Words ----------
bow = CountVectorizer ( stop_words = " english " )
X_bow = bow . fit_transform ( df [ " clean " ])
print ( " \ nBag - of - Words matrix shape : " , X_bow . shape )
# ---------- 4. TF - IDF with unigrams + bigrams ----------
tfidf = TfidfVectorizer ( stop_words = " english " , ngram_range =(1 , 2) )
X_tfidf = tfidf . fit_transform ( df [ " clean " ])
print ( " TF - IDF (1 ,2) - gram matrix shape : " , X_tfidf . shape )
terms = pd . Series ( X_tfidf [ df [ " label " ]. values == " spam " ]. mean ( axis =0) . A1 ,
index = tfidf . get_feature_names_out () )
print ( " \ nTop 8 TF - IDF terms in spam messages : " )
print ( terms . sort_values ( ascending = False ) . head (8) . round (4) )
# ---------- Visualise class - wise feature means ----------
means = df . groupby ( " label " ) [[ " char_len " , " digit_count " , " exclaim " ,
" spam_kw " ]]. mean () . T
means . plot ( kind = " bar " , figsize =(7 , 3.8) , color =[ " seagreen " , " indianred " ] ,
rot =0 , title = " Average Engineered Feature Value : Ham vs Spam " )
plt . ylabel ( " Mean value " ) ; plt . tight_layout ()
plt . savefig ( " exp7_plot . png " , dpi =150)
plt . show ()