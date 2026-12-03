import pandas as pd
import numpy as np
import matplotlib . pyplot as plt
pd . set_option ( " display . width " , 100)
# A small employee dataset with missing values , duplicates and bad entries
df = pd . DataFrame ({
" ID " : [101 , 102 , 103 , 104 , 105 , 106 , 107 , 108 , 108 , 110] ,
" Name " : [ " Arif " , " Bina " , " Chandan " , None , " Esha " ,
" Farid " , " Gazi " , " Hena " , " Hena " , " Imran " ] ,
" Age " : [25 , np . nan , 31 , 28 , 35 , np . nan , 41 , 29 , 29 , 300] ,
" Salary " : [32000 , 45000 , np . nan , 38000 , 52000 ,
41000 , np . nan , 36000 , 36000 , 47000] ,
" Dept " : [ " CSE " , " EEE " , " CSE " , np . nan , " CSE " ,
" EEE " , " ME " , " CSE " , " CSE " , np . nan ] ,
})
print ( " Original dataset :\ n " , df )
print ( " \ nMissing values per column :\ n " , df . isnull () . sum () )
print ( " Total missing cells : " , df . isnull () . sum () . sum () )
print ( " Missing (%) :\ n " , ( df . isnull () . mean () * 100) . round (1) )
before = df . isnull ()
# ---- 1. Remove duplicate rows ----
clean = df . drop_duplicates () . copy ()
print ( " \ nRows after removing duplicates : " , len ( clean ) )
# ---- 2. Handle invalid values ( Age 300 is impossible ) ----
clean . loc [( clean [ " Age " ] < 18) | ( clean [ " Age " ] > 65) , " Age " ] = np . nan
# ---- 3. Drop rows where the identifying field ( Name ) is missing ----
clean = clean . dropna ( subset =[ " Name " ])
# ---- 4. Impute : numeric -> mean / median , categorical -> mode ----
clean [ " Age " ] = clean [ " Age " ]. fillna ( clean [ " Age " ]. median () )
clean [ " Salary " ] = clean [ " Salary " ]. fillna ( clean [ " Salary " ]. mean () )
clean [ " Dept " ] = clean [ " Dept " ]. fillna ( clean [ " Dept " ]. mode () [0])
# ---- 5. Fix data types ----
clean [ " Age " ] = clean [ " Age " ]. astype ( int )
clean [ " Salary " ] = clean [ " Salary " ]. round (0) . astype ( int )
clean = clean . reset_index ( drop = True )
print ( " \ nCleaned dataset :\ n " , clean )
print ( " \ nMissing values after cleaning : " , clean . isnull () . sum () . sum () )
print ( " Final shape : " , clean . shape )
# Alternative strategies on the original Salary column
print ( " \ nSalary imputation comparison : " )
print ( " ffill : " , df [ " Salary " ]. ffill () . astype ( int ) . tolist () )
print ( " interp : " , df [ " Salary " ]. interpolate () . astype ( int ) . tolist () )
# ---------- Visualise missingness ----------
fig , ax = plt . subplots (1 , 2 , figsize =(10 , 3.6) )
ax [0]. imshow ( before . values , cmap = " Reds " , aspect = " auto " )
ax [0]. set_title ( " Missing Values : Before ( red = missing ) " )
ax [0]. set_xticks ( range ( df . shape [1]) ) ; ax [0]. set_xticklabels ( df . columns )
ax [0]. set_ylabel ( " Row index " )
ax [1]. imshow ( clean . isnull () . values , cmap = " Reds " , aspect = " auto " , vmin =0 , vmax =1)
ax [1]. set_title ( " Missing Values : After Cleaning " )
ax [1]. set_xticks ( range ( clean . shape [1]) ) ; ax [1]. set_xticklabels ( clean . columns )
plt . tight_layout ()
plt . savefig ( " exp6_plot . png " , dpi =150)
plt . show ()