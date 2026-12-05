# Binary Classification: Pass/Fail Prediction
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
ax [0]. set_ylim (35 , 105) ; ax [0]. set_xlabel ( " Study hours " ) ; ax [0]. set_ylabel ( "
Attendance % " )
ax [0]. set_title ( " Pass / Fail with Decision Boundary " ) ; ax [0]. legend ( fontsize =8)
ConfusionMatrixDisplay ( confusion_matrix ( yte , pred ) , display_labels =[ " Fail " , " Pass " ]) .
plot (
ax = ax [1] , cmap = " Blues " , colorbar = False )
ax [1]. set_title ( " Confusion Matrix ( test set ) " )
plt . tight_layout () ; plt . savefig ( " exp17_plot . png " , dpi =150) ; plt . show ()
