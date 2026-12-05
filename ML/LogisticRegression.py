# Logistic Regression: Predict Heart Disease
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
