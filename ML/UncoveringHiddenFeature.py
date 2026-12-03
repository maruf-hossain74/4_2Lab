import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_wine
from sklearn . feature_selection import mutual_info_classif , mutual_info_regression
# ---------- Part A : hidden non - linear relationship ----------
rng = np . random . default_rng (42)
x = rng . uniform ( -3 , 3 , 500)
y_lin = 2 * x + rng . normal (0 , 0.5 , 500) # linear
y_quad = x ** 2 + rng . normal (0 , 0.5 , 500) # non - linear (U - shape )
y_rand = rng . normal (0 , 1 , 500) # no relation
print ( " Part A : Pearson correlation vs Mutual Information " )
print ( f " { ' Relation ': <12}{ ' Pearson r ': >12}{ ' MI ( nats ) ': >12} " )
for name , yy in [( " Linear " , y_lin ) , ( " Quadratic " , y_quad ) , ( " Random " , y_rand ) ]:
r = np . corrcoef (x , yy ) [0 , 1]
mi = mutual_info_regression ( x . reshape ( -1 , 1) , yy , random_state =0) [0]
print ( f " { name : <12}{ r : >12.4 f }{ mi : >12.4 f } " )
# ---------- Part B : MI feature ranking on the Wine dataset ----------
wine = load_wine ( as_frame = True )
X , y = wine . data , wine . target
mi = mutual_info_classif (X , y , random_state =0)
corr = X . corrwith ( y ) . abs ()
res = pd . DataFrame ({ " MI " : mi , " | Pearson r | " : corr . values } ,
index = X . columns ) . sort_values ( " MI " , ascending = False )
print ( " \ nPart B : Wine dataset " , X . shape , " - MI with class label " )
print ( res . round (4) )
print ( " \ nTop 5 features by MI : " , res . index [:5]. tolist () )
print ( " Top 5 features by | r | : " ,
res . sort_values ( " | Pearson r | " , ascending = False ) . index [:5]. tolist () )
# ---------- Plots ----------
fig , ax = plt . subplots (1 , 2 , figsize =(12 , 4.2) )
ax [0]. scatter (x , y_quad , s =8 , alpha =0.6 , color = " purple " )
r_q = np . corrcoef (x , y_quad ) [0 , 1]
mi_q = mutual_info_regression ( x . reshape ( -1 , 1) , y_quad , random_state =0) [0]
ax [0]. set_title ( f " Hidden relation y = x$ ^2 $ : r = { r_q :.3 f } , MI = { mi_q :.3 f } " )
ax [0]. set_xlabel ( " x " ) ; ax [0]. set_ylabel ( " y " )
r2 = res . iloc [:: -1]
ax [1]. barh ( r2 . index , r2 [ " MI " ] , color = " teal " )
ax [1]. set_title ( " Mutual Information with Wine Class " )
ax [1]. set_xlabel ( " MI score ( nats ) " )
plt . tight_layout ()
plt . savefig ( " exp10_plot . png " , dpi =150)
plt . show ()