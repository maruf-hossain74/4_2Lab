# Simple Linear Regression: Predict Salary from Experience
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_squared_error , mean_absolute_error , r2_score
# ---------- Synthetic data : salary ( in thousand BDT ) vs experience ( years )
rng = np . random . default_rng (42)
exp_years = np . round ( rng . uniform (0 , 15 , 60) , 1)
salary = 25 + 4.5 * exp_years + rng . normal (0 , 6 , 60)
df = pd . DataFrame ({ " Experience " : exp_years , " Salary " : np . round ( salary , 1) })
print ( df . head () )
print ( " \ nCorrelation : " , round ( df [ " Experience " ]. corr ( df [ " Salary " ]) , 4) )
X = df [[ " Experience " ]]; y = df [ " Salary " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept ( b0 ) : { model . intercept_ :.4 f } " )
print ( f " Slope ( b1 ) : { model . coef_ [0]:.4 f } " )
print ( f " Equation : Salary = { model . intercept_ :.2 f } + { model . coef_ [0]:.2 f } xExperience " )
pred = model . predict ( Xte )
print ( f " \ nMAE : { mean_absolute_error ( yte , pred ) :.4 f } " )
print ( f " MSE : { mean_squared_error ( yte , pred ) :.4 f } " )
print ( f " RMSE : { np . sqrt ( mean_squared_error ( yte , pred ) ) :.4 f } " )
print ( f " R ^2 : { r2_score ( yte , pred ) :.4 f } " )
for yrs in [2 , 5 , 10]:
p = model . predict ( pd . DataFrame ({ " Experience " : [ yrs ]}) ) [0]
print ( f " Predicted salary for { yrs : >2} years experience : { p :.2 f } " )
plt . figure ( figsize =(7 , 4) )
plt . scatter ( Xtr , ytr , label = " Train " , alpha =0.7)
plt . scatter ( Xte , yte , color = " orange " , label = " Test " , alpha =0.9)
xs = np . linspace (0 , 15 , 100) . reshape ( -1 , 1)
plt . plot ( xs , model . predict ( pd . DataFrame ( xs , columns =[ " Experience " ]) ) , "r - " , label = "
Regression line " )
plt . xlabel ( " Experience ( years ) " ) ; plt . ylabel ( " Salary ( thousand BDT ) " )
plt . title ( " Simple Linear Regression : Salary vs Experience " )
plt . legend () ; plt . tight_layout ()
plt . savefig ( " exp14_plot . png " , dpi =150) ; plt . show ()
Problem 15: Linear Regression: Predict House Price
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_squared_error , r2_score
# ---------- Synthetic house data : price ( lakh BDT ) from area ( sq ft ) ----------
rng = np . random . default_rng (7)
area = rng . integers (600 , 3200 , 120)
price = 8 + 0.035 * area + rng . normal (0 , 12 , 120)
df = pd . DataFrame ({ " Area " : area , " Price " : np . round ( price , 1) })
print ( df . describe () . round (2) )
2
X = df [[ " Area " ]]; y = df [ " Price " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.25 , random_state =1)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept : { model . intercept_ :.4 f } " )
print ( f " Coefficient ( price per sq ft ) : { model . coef_ [0]:.5 f } " )
pred_tr , pred = model . predict ( Xtr ) , model . predict ( Xte )
print ( f " \ nTrain R ^2 : { r2_score ( ytr , pred_tr ) :.4 f } " )
print ( f " Test R ^2 : { r2_score ( yte , pred ) :.4 f } " )
print ( f " Test RMSE : { np . sqrt ( mean_squared_error ( yte , pred ) ) :.4 f } lakh BDT " )
for a in [900 , 1500 , 2500]:
p = model . predict ( pd . DataFrame ({ " Area " : [ a ]}) ) [0]
print ( f " Predicted price for { a } sq ft : { p :.2 f } lakh " )
resid = yte - pred
print ( f " \ nMean residual : { resid . mean () :.4 f } Std of residual : { resid . std () :.4 f } " )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. scatter ( Xte , yte , label = " Actual " , alpha =0.7)
xs = pd . DataFrame ({ " Area " : np . linspace (600 , 3200 , 50) })
ax [0]. plot ( xs [ " Area " ] , model . predict ( xs ) , "r - " , label = " Fitted line " )
ax [0]. set_xlabel ( " Area ( sq ft ) " ) ; ax [0]. set_ylabel ( " Price ( lakh BDT ) " )
ax [0]. set_title ( " House Price vs Area ( test data ) " ) ; ax [0]. legend ()
ax [1]. scatter ( pred , resid , alpha =0.7 , color = " purple " )
ax [1]. axhline (0 , color = " k " , ls = " --" )
ax [1]. set_xlabel ( " Predicted price " ) ; ax [1]. set_ylabel ( " Residual " )
ax [1]. set_title ( " Residual Plot " )
plt . tight_layout () ; plt . savefig ( " exp15_plot . png " , dpi =150) ; plt . show ()
Problem 16: Multiple Regression: Predict Student Exam Score
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_absolute_error , r2_score
pd . set_option ( " display . width " , 100)
rng = np . random . default_rng (3)
n = 150
study = np . round ( rng . uniform (1 , 10 , n ) , 1) # hours / day
attend = np . round ( rng . uniform (50 , 100 , n ) , 0) # attendance %
sleep = np . round ( rng . uniform (4 , 9 , n ) , 1) # hours / night
score = 5 + 4.0* study + 0.25* attend + 1.5* sleep + rng . normal (0 , 4 , n )
df = pd . DataFrame ({ " StudyHours " : study , " Attendance " : attend ,
" SleepHours " : sleep , " Score " : np . clip ( np . round ( score , 1) , 0 , 100)
})
print ( df . head () )
print ( " \ nCorrelation with Score :\ n " , df . corr () [ " Score " ]. drop ( " Score " ) . round (3) )
X = df [[ " StudyHours " , " Attendance " , " SleepHours " ]]; y = df [ " Score " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept : { model . intercept_ :.4 f } " )
for f , c in zip ( X . columns , model . coef_ ) :
print ( f " coef [{ f : <10}] = { c :.4 f } " )
pred = model . predict ( Xte )
n_te , k = len ( yte ) , X . shape [1]
3
r2 = r2_score ( yte , pred )
adj = 1 - (1 - r2 ) * ( n_te - 1) / ( n_te - k - 1)
print ( f " \ nTest R ^2 : { r2 :.4 f } " )
print ( f " Adjusted R ^2 : { adj :.4 f } " )
print ( f " MAE : { mean_absolute_error ( yte , pred ) :.4 f } " )
new = pd . DataFrame ({ " StudyHours " : [6] , " Attendance " : [85] , " SleepHours " : [7]})
print ( f " \ nPredicted score (6 h study , 85% attendance , 7 h sleep ) : { model . predict ( new )
[0]:.2 f } " )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. scatter ( yte , pred , alpha =0.7)
lim = [ yte . min () , yte . max () ]
ax [0]. plot ( lim , lim , "r - - " ) ; ax [0]. set_xlabel ( " Actual score " ) ; ax [0]. set_ylabel ( "
Predicted score " )
ax [0]. set_title ( " Actual vs Predicted Exam Score " )
ax [1]. barh ( X . columns , model . coef_ , color = " teal " )
ax [1]. set_title ( " Regression Coefficients " ) ; ax [1]. set_xlabel ( " Score change per unit " )
plt . tight_layout () ; plt . savefig ( " exp16_plot . png " , dpi =150) ; plt . show ()
Problem 17: Binary Classication: Pass/Fail Prediction
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LogisticRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import ( accuracy_score , precision_score , recall_score ,
f1_score , confusion_matrix , ConfusionMatrixDisplay )
rng = np . random . default_rng (11)
n = 200
hours = np . round ( rng . uniform (0 , 10 , n ) , 1)
attend = np . round ( rng . uniform (40 , 100 , n ) , 0)
logit = -9 + 0.7 * hours + 0.07 * attend + rng . normal (0 , 0.8 , n )
passed = ( rng . random ( n ) < 1 / (1 + np . exp ( - logit ) ) ) . astype ( int )
df = pd . DataFrame ({ " StudyHours " : hours , " Attendance " : attend , " Pass " : passed })
print ( df . head () )
print ( " \ nClass balance : " , df [ " Pass " ]. value_counts () . to_dict () )
X = df [[ " StudyHours " , " Attendance " ]]; y = df [ " Pass " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.25 , random_state =42 , stratify
= y )
model = LogisticRegression () . fit ( Xtr , ytr )
pred = model . predict ( Xte )
print ( f " \ nAccuracy : { accuracy_score ( yte , pred ) :.4 f } " )
print ( f " Precision : { precision_score ( yte , pred ) :.4 f } " )
print ( f " Recall : { recall_score ( yte , pred ) :.4 f } " )
print ( f " F1 - score : { f1_score ( yte , pred ) :.4 f } " )
print ( " Confusion matrix :\ n " , confusion_matrix ( yte , pred ) )
student = pd . DataFrame ({ " StudyHours " : [3 , 7] , " Attendance " : [60 , 90]})
for row , p in zip ( student . values , model . predict_proba ( student ) [: , 1]) :
print ( f " Student { row }: P ( pass ) = { p :.3 f } -> { ' Pass ' if p >= 0.5 else ' Fail '} " )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
for lab , c , m in [(1 , " tab : green " , " o " ) , (0 , " tab : red " , " x " ) ]:
s = df [ df [ " Pass " ] == lab ]
ax [0]. scatter ( s [ " StudyHours " ] , s [ " Attendance " ] , c =c , marker =m ,
label = " Pass " if lab else " Fail " , alpha =0.7)
w , b = model . coef_ [0] , model . intercept_ [0]
xs = np . linspace (0 , 10 , 50)
ax [0]. plot ( xs , -( b + w [0] * xs ) / w [1] , "k - - " , label = " Decision boundary " )
4
ax [0]. set_ylim (35 , 105) ; ax [0]. set_xlabel ( " Study hours " ) ; ax [0]. set_ylabel ( "
Attendance % " )
ax [0]. set_title ( " Pass / Fail with Decision Boundary " ) ; ax [0]. legend ( fontsize =8)
ConfusionMatrixDisplay ( confusion_matrix ( yte , pred ) , display_labels =[ " Fail " , " Pass " ]) .
plot (
ax = ax [1] , cmap = " Blues " , colorbar = False )
ax [1]. set_title ( " Confusion Matrix ( test set ) " )
plt . tight_layout () ; plt . savefig ( " exp17_plot . png " , dpi =150) ; plt . show ()
Problem 18: Logistic Regression: Predict Heart Disease
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LogisticRegression
from sklearn . preprocessing import StandardScaler
from sklearn . pipeline import make_pipeline
from sklearn . model_selection import train_test_split
from sklearn . metrics import ( accuracy_score , classification_report ,
confusion_matrix , roc_auc_score , roc_curve )
# Synthetic heart - disease style data ( clinical features )
rng = np . random . default_rng (21)
n = 400
age = rng . integers (30 , 80 , n )
chol = rng . normal (240 , 45 , n ) . round ()
bp = rng . normal (130 , 18 , n ) . round ()
maxhr = (200 - 0.7 * age + rng . normal (0 , 14 , n ) ) . round ()
smoker = rng . integers (0 , 2 , n )
logit = -14 + 0.06* age + 0.012* chol + 0.03* bp - 0.02* maxhr + 0.9* smoker + 5.0
risk = 1 / (1 + np . exp ( - logit ) )
target = ( rng . random ( n ) < risk ) . astype ( int )
df = pd . DataFrame ({ " age " : age , " chol " : chol , " trestbps " : bp ,
" thalach " : maxhr , " smoker " : smoker , " target " : target })
print ( df . head () )
print ( " \ nHeart disease cases : " , df [ " target " ]. value_counts () . to_dict () )
X = df . drop ( columns = " target " ) ; y = df [ " target " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.25 , random_state =42 , stratify
= y )
model = make_pipeline ( StandardScaler () , LogisticRegression ( max_iter =1000) ) . fit ( Xtr ,
ytr )
pred = model . predict ( Xte ) ; prob = model . predict_proba ( Xte ) [: , 1]
print ( f " \ nAccuracy : { accuracy_score ( yte , pred ) :.4 f } " )
print ( f " ROC - AUC : { roc_auc_score ( yte , prob ) :.4 f } " )
print ( " \ nConfusion matrix :\ n " , confusion_matrix ( yte , pred ) )
print ( " \ n " , classification_report ( yte , pred , target_names =[ " No disease " , " Disease " ]) )
coefs = pd . Series ( model [ -1]. coef_ [0] , index = X . columns ) . sort_values ()
print ( " Standardised coefficients ( log - odds ) :\ n " , coefs . round (3) )
print ( " \ nOdds ratios per 1 SD increase :\ n " , np . exp ( coefs ) . round (3) )
fpr , tpr , _ = roc_curve ( yte , prob )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. plot ( fpr , tpr , label = f " AUC = { roc_auc_score ( yte , prob ) :.3 f } " )
ax [0]. plot ([0 , 1] , [0 , 1] , "k - - " ) ; ax [0]. set_xlabel ( " False positive rate " )
ax [0]. set_ylabel ( " True positive rate " ) ; ax [0]. set_title ( " ROC Curve " ) ; ax [0]. legend ()
ax [1]. barh ( coefs . index , coefs . values , color =[ " indianred " if v > 0 else " steelblue "
for v in coefs ])
ax [1]. set_title ( " Standardised Coefficients " ) ; ax [1]. set_xlabel ( " Log - odds " )
plt . tight_layout () ; plt . savefig ( " exp18_plot . png " , dpi =150) ; plt . show ()
5
Problem 19: Naïve Bayes: Email Spam Detection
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
6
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
Problem 20: Complete ML Pipeline: Student Performance Prediction
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . model_selection import train_test_split , cross_val_score ,
StratifiedKFold
from sklearn . preprocessing import StandardScaler , OneHotEncoder
from sklearn . compose import ColumnTransformer
from sklearn . impute import SimpleImputer
from sklearn . pipeline import Pipeline
from sklearn . linear_model import LogisticRegression
from sklearn . neighbors import KNeighborsClassifier
from sklearn . tree import DecisionTreeClassifier
from sklearn . ensemble import RandomForestClassifier
from sklearn . svm import SVC
from sklearn . metrics import accuracy_score , precision_score , recall_score , f1_score
# ---------- 1. Data ( synthetic student records ) ----------
rng = np . random . default_rng (5)
n = 500
df = pd . DataFrame ({
" study_hours " : rng . uniform (0 , 10 , n ) . round (1) ,
" attendance " : rng . uniform (40 , 100 , n ) . round (0) ,
" prev_gpa " : rng . uniform (2.0 , 4.0 , n ) . round (2) ,
" sleep_hours " : rng . uniform (4 , 9 , n ) . round (1) ,
" internet " : rng . choice ([ " good " , " poor " ] , n ) ,
})
z = ( -12 + 0.5* df . study_hours + 0.04* df . attendance + 1.6* df . prev_gpa
+ 0.2* df . sleep_hours + 0.5*( df . internet == " good " ) + rng . normal (0 , 1.0 , n ) )
df [ " result " ] = ( z > 0) . astype ( int ) # 1 = pass
df . loc [ rng . choice (n , 25 , replace = False ) , " attendance " ] = np . nan # missing values
print ( " Shape : " , df . shape , " | Missing : " , df . isnull () . sum () . sum () ,
" | Pass rate : " , round ( df . result . mean () , 3) )
# ---------- 2. Split ----------
X , y = df . drop ( columns = " result " ) , df [ " result " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42 , stratify =
y )
# ---------- 3. Preprocessing ----------
num = [ " study_hours " , " attendance " , " prev_gpa " , " sleep_hours " ]
prep = ColumnTransformer ([
( " num " , Pipeline ([( " imp " , SimpleImputer ( strategy = " median " ) ) ,
( " sc " , StandardScaler () ) ]) , num ) ,
( " cat " , OneHotEncoder ( drop = " if_binary " ) , [ " internet " ]) ,
])
# ---------- 4. Models ----------
models = {
" Logistic Regression " : LogisticRegression ( max_iter =1000) ,
" KNN " : KNeighborsClassifier ( n_neighbors =7) ,
7
" Decision Tree " : DecisionTreeClassifier ( max_depth =5 , random_state =42) ,
" Random Forest " : RandomForestClassifier ( n_estimators =200 , random_state =42) ,
" SVM ( RBF ) " : SVC ( kernel = " rbf " , C =1.0) ,
}
cv = StratifiedKFold (5 , shuffle = True , random_state =42)
rows = []
for name , clf in models . items () :
pipe = Pipeline ([( " prep " , prep ) , ( " clf " , clf ) ])
cv_acc = cross_val_score ( pipe , Xtr , ytr , cv = cv , scoring = " accuracy " )
pipe . fit ( Xtr , ytr ) ; p = pipe . predict ( Xte )
rows . append ({ " Model " : name , " CV_acc " : cv_acc . mean () , " CV_std " : cv_acc . std () ,
" Test_acc " : accuracy_score ( yte , p ) ,
" Precision " : precision_score ( yte , p ) ,
" Recall " : recall_score ( yte , p ) , " F1 " : f1_score ( yte , p ) })
res = pd . DataFrame ( rows ) . sort_values ( " Test_acc " , ascending = False )
print ( " \ n " , res . to_string ( index = False , float_format = " %.4 f " ) )
print ( " \ nBest model on test set : " , res . iloc [0][ " Model " ])
rf = Pipeline ([( " prep " , prep ) , ( " clf " , models [ " Random Forest " ]) ]) . fit ( Xtr , ytr )
names = num + [ " internet " ]
imp = pd . Series ( rf [ -1]. feature_importances_ , index = names ) . sort_values ( ascending = False
)
print ( " \ nRandom Forest feature importance :\ n " , imp . round (3) )
fig , ax = plt . subplots (1 , 2 , figsize =(12 , 4) )
r = res . iloc [:: -1]
ax [0]. barh ( r [ " Model " ] , r [ " Test_acc " ] , color = " steelblue " , label = " Test " )
ax [0]. errorbar ( r [ " CV_acc " ] , r [ " Model " ] , xerr = r [ " CV_std " ] , fmt = " o " , color = " k " , label = "
5 - fold CV " )
ax [0]. set_xlim (0.7 , 1.0) ; ax [0]. set_xlabel ( " Accuracy " )
ax [0]. set_title ( " Model Comparison " ) ; ax [0]. legend ( loc = " lower right " , fontsize =8)
ax [1]. barh ( imp . index [:: -1] , imp . values [:: -1] , color = " seagreen " )
ax [1]. set_title ( " Random Forest Feature Importance " )
plt . tight_layout () ; plt . savefig ( " exp20_plot . png " , dpi =150) ; plt . show ()