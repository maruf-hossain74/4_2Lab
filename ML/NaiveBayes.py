#Naïve Bayes: Email Spam Detection
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . feature_extraction . text import CountVectorizer
from sklearn . naive_bayes import MultinomialNB
from sklearn . model_selection import train_test_split
from sklearn . metrics import ( accuracy_score , classification_report ,
confusion_matrix , ConfusionMatrixDisplay )
spam = [
" win a free prize now " , " claim your free reward today " , " urgent your account is
suspended click here " ,
" congratulations you won a lottery " , " free cash offer limited time " , " get cheap
loans instantly apply now " ,
" exclusive deal buy now and save " , " you have been selected for a free gift " , " win
money fast click link " ,
" limited offer free entry win iphone " , " act now to claim your prize " , " earn money
from home free guide " ,
" cheap meds online no prescription " , " your reward is waiting claim now " , " free
ringtones text now " ,
" final notice claim your cash prize " , " lowest price guaranteed buy now " , " winner
selected click to claim " ,
" double your income free trial " , " urgent offer expires today call now " ]
ham = [
" are we meeting for lunch today " , " please send me the lab report " , " the class is
rescheduled to monday " ,
" can you share the assignment notes " , " see you at the library tomorrow " , " happy
birthday hope you have a great day " ,
" meeting agenda attached for review " , " thanks for helping with the project " , " dinner
is ready come home " ,
" please review my code before submission " , " the exam schedule has been published " , "
i will call you after the class " ,
" do you have the slides from today " , " lets discuss the report on friday " , " reminder
project deadline is next week " ,
" got your message will reply soon " , " bring your laptop for the lab tomorrow " , " good
luck for your presentation " ,
" the supervisor wants to meet you at noon " , " can we move the meeting to three pm " ]
df = pd . DataFrame ({ " text " : spam + ham , " label " : [1]* len ( spam ) + [0]* len ( ham ) })
print ( " Emails : " , len ( df ) , " | spam : " , df . label . sum () , " | ham : " , ( df . label == 0) . sum () )
Xtr_t , Xte_t , ytr , yte = train_test_split ( df . text , df . label , test_size =0.3 ,
random_state =42 , stratify = df . label )
vec = CountVectorizer ()
Xtr = vec . fit_transform ( Xtr_t ) ; Xte = vec . transform ( Xte_t )
print ( " Vocabulary size : " , len ( vec . vocabulary_ ) )
nb = MultinomialNB ( alpha =1.0) . fit ( Xtr , ytr )
pred = nb . predict ( Xte )
print ( f " \ nAccuracy : { accuracy_score ( yte , pred ) :.4 f } " )
print ( " Confusion matrix :\ n " , confusion_matrix ( yte , pred ) )
print ( classification_report ( yte , pred , target_names =[ " Ham " , " Spam " ]) )
print ( " Priors P ( ham ) , P ( spam ) : " , np . exp ( nb . class_log_prior_ ) . round (3) )
fn = np . array ( vec . get_feature_names_out () )
diff = nb . feature_log_prob_ [1] - nb . feature_log_prob_ [0]
print ( " Most spam - indicating words : " , fn [ np . argsort ( diff ) [ -6:][:: -1]]. tolist () )
print ( " Most ham - indicating words : " , fn [ np . argsort ( diff ) [:6]]. tolist () )
tests = [ " free prize claim now " , " lab report meeting tomorrow " , " urgent click to win
cash " ]
for t , p , pr in zip ( tests , nb . predict ( vec . transform ( tests ) ) , nb . predict_proba ( vec .
transform ( tests ) ) [: , 1]) :
print ( f " '{ t } ' -> { ' Spam ' if p else ' Ham '} ( P ( spam ) = { pr :.3 f }) " )
top = np . argsort ( diff )
sel = np . concatenate ([ top [:6] , top [ -6:]])
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. barh ( fn [ sel ] , diff [ sel ] , color =[ " steelblue " ]*6 + [ " indianred " ]*6)
ax [0]. set_title ( " Log - ratio of word probabilities ( spam vs ham ) " )
ConfusionMatrixDisplay ( confusion_matrix ( yte , pred ) , display_labels =[ " Ham " , " Spam " ]) .
plot (
ax = ax [1] , cmap = " Blues " , colorbar = False )
ax [1]. set_title ( " Confusion Matrix " )
plt . tight_layout () ; plt . savefig ( " exp19_plot . png " , dpi =150) ; plt . show ()
