import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_breast_cancer
from sklearn . feature_selection import SelectKBest , chi2
from sklearn . preprocessing import MinMaxScaler
from sklearn . model_selection import train_test_split
from sklearn . linear_model import LogisticRegression
data = load_breast_cancer ( as_frame = True )
X , y = data . data , data . target
print ( " Dataset shape : " , X . shape , " | classes : " , y . value_counts () . to_dict () )
# chi2 needs non - negative input , scale every feature to [0 , 1]
X_scaled = pd . DataFrame ( MinMaxScaler () . fit_transform ( X ) , columns = X . columns )
# ---- Compute chi - square score and p - value of every feature ----
selector = SelectKBest ( score_func = chi2 , k =10)
selector . fit ( X_scaled , y )
scores = pd . DataFrame ({ " feature " : X . columns ,
" chi2 " : selector . scores_ ,
" p_value " : selector . pvalues_ }
) . sort_values ( " chi2 " , ascending = False )
print ( " \ nTop 10 features by chi - square score : " )
print ( scores . head (10) . to_string ( index = False , float_format = " %.4 g " ) )
print ( " \ nBottom 5 features : " )
print ( scores . tail (5) . to_string ( index = False , float_format = " %.4 g " ) )
selected = X . columns [ selector . get_support () ]. tolist ()
print ( " \ nSelected ( k =10) : " , selected )
# ---- Accuracy for different k ----
Xtr , Xte , ytr , yte = train_test_split ( X_scaled , y , test_size =0.25 ,
random_state =42 , stratify = y )
print ( " \ n k Accuracy ( Logistic Regression ) " )
for k in [2 , 5 , 10 , 15 , 20 , 30]:
sel = SelectKBest ( chi2 , k = k ) . fit ( Xtr , ytr )
acc = LogisticRegression ( max_iter =5000) . fit ( sel . transform ( Xtr ) , ytr ) \
. score ( sel . transform ( Xte ) , yte )
print ( f " { k : >2} { acc :.4 f } " )
# ---- Bar chart of chi - square scores ----
top = scores . head (15) . iloc [:: -1]
colors = [ " seagreen " if f in selected else " lightgray " for f in top [ " feature " ]]
plt . figure ( figsize =(7.5 , 4.8) )
plt . barh ( top [ " feature " ] , top [ " chi2 " ] , color = colors )
plt . xlabel ( " Chi - square score " )
plt . title ( " Top -15 Features by Chi - Square ( green = selected , k =10) " )
plt . tight_layout ()
plt . savefig ( " exp9_plot . png " , dpi =150)
plt . show ()