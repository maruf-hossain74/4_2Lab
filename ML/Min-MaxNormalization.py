import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_wine
from sklearn . preprocessing import MinMaxScaler
from sklearn . model_selection import train_test_split
from sklearn . neighbors import KNeighborsClassifier
pd . set_option ( " display . width " , 100)
wine = load_wine ( as_frame = True )
cols = [ " alcohol " , " malic_acid " , " magnesium " , " proline " ]
X = wine . data [ cols ]
y = wine . target
print ( " Before scaling ( range of each feature ) : " )
print ( X . describe () . loc [[ " min " , " max " , " mean " ]]. round (2) )
# ---------- Manual Min - Max : x ' = ( x - min ) / ( max - min ) ----------
X_manual = ( X - X . min () ) / ( X . max () - X . min () )
# ---------- scikit - learn MinMaxScaler ----------
scaler = MinMaxScaler () # default range (0 , 1)
X_scaled = pd . DataFrame ( scaler . fit_transform ( X ) , columns = cols )
print ( " \ nAfter Min - Max scaling : " )
print ( X_scaled . describe () . loc [[ " min " , " max " , " mean " ]]. round (4) )
print ( " \ nManual == sklearn ? " , np . allclose ( X_manual . values , X_scaled . values ) )
print ( " Learned data_min_ : " , scaler . data_min_ )
print ( " Learned data_max_ : " , scaler . data_max_ )
print ( " \ nFirst 3 rows before :\ n " , X . head (3) )
print ( " First 3 rows after :\ n " , X_scaled . head (3) . round (4) )
# custom range [ -1 , 1] and inverse transform
s2 = MinMaxScaler ( feature_range =( -1 , 1) ) . fit ( X )
print ( " \ nRange ( -1 ,1) min / max : " , s2 . transform ( X ) . min () . round (2) ,
s2 . transform ( X ) . max () . round (2) )
print ( " Inverse transform recovers original ? " ,
np . allclose ( scaler . inverse_transform ( X_scaled ) , X ) )
# ---------- Effect on a distance - based model ( KNN ) ----------
Xtr , Xte , ytr , yte = train_test_split ( wine . data , y , test_size =0.3 ,
random_state =42 , stratify = y )
knn = KNeighborsClassifier ( n_neighbors =5)
acc_raw = knn . fit ( Xtr , ytr ) . score ( Xte , yte )
mm = MinMaxScaler () . fit ( Xtr ) # fit on training data only
acc_mm = knn . fit ( mm . transform ( Xtr ) , ytr ) . score ( mm . transform ( Xte ) , yte )
print ( f " \ nKNN accuracy without scaling : { acc_raw :.4 f } " )
print ( f " KNN accuracy with Min - Max : { acc_mm :.4 f } " )
# ---------- Before / after visualisation ----------
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 3.8) )
ax [0]. boxplot ([ X [ c ] for c in cols ] , tick_labels = cols )
ax [0]. set_title ( " Before Scaling ( original units ) " ) ; ax [0]. set_yscale ( " log " )
ax [1]. boxplot ([ X_scaled [ c ] for c in cols ] , tick_labels = cols )
ax [1]. set_title ( " After Min - Max Scaling [0 , 1] " )
plt . tight_layout ()
plt . savefig ( " exp11_plot . png " , dpi =150)
plt . show ()