# Complete ML Pipeline: Student Performance Prediction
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