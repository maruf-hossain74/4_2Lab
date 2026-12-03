import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_breast_cancer
from sklearn . model_selection import train_test_split
from sklearn . linear_model import LogisticRegression
from sklearn . tree import DecisionTreeClassifier
from sklearn . preprocessing import StandardScaler
from sklearn . pipeline import make_pipeline
X , y = load_breast_cancer ( return_X_y = True )
print ( " Dataset : " , X . shape )
ratios = [0.5 , 0.4 , 0.3 , 0.2 , 0.1] # test - set fractions
seeds = range (20) # repeat each split 20 times
models = {
" LogReg " : make_pipeline ( StandardScaler () , LogisticRegression ( max_iter =5000) ) ,
" DTree " : DecisionTreeClassifier ( random_state =0) ,
}
rows = []
for t in ratios :
for name , model in models . items () :
tr_acc , te_acc = [] , []
for s in seeds :
Xtr , Xte , ytr , yte = train_test_split (
X , y , test_size =t , random_state =s , stratify = y )
model . fit ( Xtr , ytr )
tr_acc . append ( model . score ( Xtr , ytr ) )
te_acc . append ( model . score ( Xte , yte ) )
rows . append ({ " Split " : f " { int ((1 - t ) *100) }/{ int ( t *100) } " ,
" Model " : name , " Train_n " : len ( ytr ) , " Test_n " : len ( yte ) ,
" Train_acc " : np . mean ( tr_acc ) , " Test_acc " : np . mean ( te_acc ) ,
" Test_std " : np . std ( te_acc ) })
res = pd . DataFrame ( rows )
print ( " \ nAverage over 20 random splits : " )
print ( res . to_string ( index = False , float_format = " %.4 f " ) )
best = res . loc [ res . groupby ( " Model " ) [ " Test_acc " ]. idxmax () , [ " Model " , " Split " ,
" Test_acc " ]]. round (4)
print ( " \ nBest split per model :\ n " , best . to_string ( index = False ) )
# ---------- Plot ----------
fig , ax = plt . subplots (1 , 2 , figsize =(12 , 4) )
for name , mk in [( " LogReg " , " o " ) , ( " DTree " , " s " ) ]:
r = res [ res [ " Model " ] == name ]
ax [0]. errorbar ( r [ " Split " ] , r [ " Test_acc " ] , yerr = r [ " Test_std " ] ,
marker = mk , capsize =4 , label = f " { name } ( test ) " )
ax [0]. plot ( r [ " Split " ] , r [ " Train_acc " ] , marker = mk , ls = " --" , alpha =0.6 ,
label = f " { name } ( train ) " )
ax [0]. set_xlabel ( " Train / Test split (%) " ) ; ax [0]. set_ylabel ( " Accuracy " )
ax [0]. set_title ( " Accuracy vs Split Ratio ( mean $ \\ pm$ std , 20 runs ) " )
ax [0]. legend ( fontsize =8)
for name in models :
r = res [ res [ " Model " ] == name ]
ax [1]. plot ( r [ " Split " ] , r [ " Test_std " ] , marker = " o " , label = name )
ax [1]. set_xlabel ( " Train / Test split (%) " ) ; ax [1]. set_ylabel ( " Std of test accuracy " )
ax [1]. set_title ( " Variability of Test Accuracy " )
ax [1]. legend ()
plt . tight_layout ()
plt . savefig ( " exp13_plot . png " , dpi =150)
plt . show ()