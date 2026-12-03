import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_breast_cancer
from sklearn . model_selection import train_test_split
from sklearn . linear_model import LogisticRegression
from sklearn . preprocessing import StandardScaler
from sklearn . pipeline import make_pipeline
data = load_breast_cancer ( as_frame = True )
X , y = data . data , data . target
print ( " Original feature count : " , X . shape [1])
# ---- Step 1: relevance = | correlation | of each feature with target ----
target_corr = X . corrwith ( y ) . abs () . sort_values ( ascending = False )
print ( " \ nTop 10 features by | correlation | with target : " )
print ( target_corr . head (10) . round (3) )
relevant = target_corr [ target_corr > 0.3]. index . tolist ()
print ( f " \ nFeatures with | r | > 0.3 : { len ( relevant ) } " )
# ---- Step 2: redundancy = remove one of each highly inter - correlated pair ----
corr = X [ relevant ]. corr () . abs ()
upper = corr . where ( np . triu ( np . ones ( corr . shape ) , k =1) . astype ( bool ) )
to_drop = set ()
for col in upper . columns :
for row in upper . index [ upper [ col ] > 0.9]:
# drop the one that is less correlated with the target
weaker = row if target_corr [ row ] < target_corr [ col ] else col
to_drop . add ( weaker )
selected = [ f for f in relevant if f not in to_drop ]
print ( f " Redundant features dropped (| r | > 0.9) : { len ( to_drop ) } " )
print ( f " Final selected features ({ len ( selected ) }) : " )
for f in selected :
print ( f " { f : <25} r_target = { target_corr [ f ]:.3 f } " )
# ---- Step 3: compare model performance ----
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.25 ,
random_state =42 , stratify = y )
model = make_pipeline ( StandardScaler () , LogisticRegression ( max_iter =5000) )
acc_all = model . fit ( Xtr , ytr ) . score ( Xte , yte )
acc_sel = model . fit ( Xtr [ selected ] , ytr ) . score ( Xte [ selected ] , yte )
print ( f " \ nAccuracy with all { X . shape [1]} features : { acc_all :.4 f } " )
print ( f " Accuracy with { len ( selected ) } selected features : { acc_sel :.4 f } " )
# ---- Heatmap of the top -12 relevant features ----
top = target_corr . head (12) . index
cm = X [ top ]. corr ()
plt . figure ( figsize =(8 , 6.5) )
plt . imshow ( cm , cmap = " coolwarm " , vmin = -1 , vmax =1)
plt . colorbar ( label = " Pearson r " )
plt . xticks ( range ( len ( top ) ) , top , rotation =90 , fontsize =8)
plt . yticks ( range ( len ( top ) ) , top , fontsize =8)
for i in range ( len ( top ) ) :
for j in range ( len ( top ) ) :
plt . text (j , i , f " { cm . iloc [i , j ]:.2 f } " , ha = " center " , va = " center " ,
fontsize =6)
plt . title ( " Correlation Heatmap ( Top -12 Target - Correlated Features ) " )
plt . tight_layout ()
plt . savefig ( " exp8_plot . png " , dpi =150)
plt . show ()