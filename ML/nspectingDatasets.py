import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_iris
pd . set_option ( " display . width " , 100)
pd . set_option ( " display . max_columns " , 10)
# Load the Iris dataset as a DataFrame
iris = load_iris ( as_frame = True )
df = iris . frame
df [ " species " ] = df [ " target " ]. map ( dict ( enumerate ( iris . target_names ) ) )
df = df . drop ( columns = " target " )
df . columns = [ " sepal_len " , " sepal_wid " , " petal_len " , " petal_wid " , " species " ]
print ( " Shape : " , df . shape )
print ( " Column names : " , list ( df . columns ) )
print ( " \ nFirst 5 rows :\ n " , df . head () )
print ( " \ nLast 3 rows :\ n " , df . tail (3) )
print ( " \ nData types and memory info : " )
df . info ()
print ( " \ nStatistical summary :\ n " , df . describe () . round (2) )
print ( " \ nMissing values per column :\ n " , df . isnull () . sum () )
print ( " \ nDuplicate rows : " , df . duplicated () . sum () )
print ( " \ nClass distribution :\ n " , df [ " species " ]. value_counts () )
print ( " \ nUnique species : " , " , " . join ( df [ " species " ]. unique () ) )
print ( " \ nMean feature value per species :\ n " ,
df . groupby ( " species " ) . mean () . round (2) )
print ( " \ nSamples with petal_len > 6.0:\ n " , df [ df [ " petal_len " ] > 6.0])
# ---------- Visual inspection ----------
fig , ax = plt . subplots (1 , 3 , figsize =(13 , 3.8) )
for col in [ " sepal_len " , " sepal_wid " , " petal_len " , " petal_wid " ]:
ax [0]. hist ( df [ col ] , bins =15 , alpha =0.55 , label = col )
ax [0]. set_title ( " Feature Histograms " ) ; ax [0]. legend ( fontsize =8)
df . boxplot ( column =[ " sepal_len " , " sepal_wid " , " petal_len " , " petal_wid " ] ,
ax = ax [1] , grid = False )
ax [1]. set_title ( " Box Plot of Features " )
colors = { " setosa " : " tab : blue " , " versicolor " : " tab : orange " ,
" virginica " : " tab : green " }
for sp , grp in df . groupby ( " species " ) :
ax [2]. scatter ( grp [ " petal_len " ] , grp [ " petal_wid " ] , label = sp ,
c = colors [ sp ] , s =18)
ax [2]. set_xlabel ( " petal_len " ) ; ax [2]. set_ylabel ( " petal_wid " )
ax [2]. set_title ( " Petal Length vs Width " ) ; ax [2]. legend ( fontsize =8)
plt . tight_layout ()
plt . savefig ( " exp5_plot . png " , dpi =150)
plt . show ()