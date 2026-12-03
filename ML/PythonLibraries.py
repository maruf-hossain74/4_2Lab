import pandas as pd
import numpy as np
import matplotlib . pyplot as plt
pd . set_option ( " display . width " , 100)
# ---------- Pandas : Series and DataFrame ----------
s = pd . Series ([3.72 , 3.45 , 3.18] , index =[ " Maruf " , " Rahim " , " Karim " ])
print ( " Series :\ n " , s , " \ n " )
df = pd . DataFrame ({
" Month " : [ " Jan " , " Feb " , " Mar " , " Apr " , " May " , " Jun " ] ,
" Sales " : [250 , 310 , 280 , 360 , 420 , 390] ,
" Expense " : [180 , 200 , 210 , 240 , 260 , 250] ,
" Region " : [ " North " , " South " , " North " , " South " , " North " , " South " ] ,
})
df [ " Profit " ] = df [ " Sales " ] - df [ " Expense " ] # new column
print ( " DataFrame :\ n " , df , " \ n " )
print ( " Selecting rows with Profit > 120:\ n " , df [ df [ " Profit " ] > 120] , " \ n " )
print ( " loc [1:3 , [ ' Month ',' Sales ']]:\ n " , df . loc [1:3 , [ " Month " , " Sales " ]] , " \ n " )
print ( " Sorted by Sales ( desc ) :\ n " ,
df . sort_values ( " Sales " , ascending = False ) . head (3) , " \ n " )
print ( " Group by Region ( sum ) :\ n " ,
df . groupby ( " Region " ) [[ " Sales " , " Profit " ]]. sum () , " \ n " )
print ( " Summary statistics :\ n " , df . describe () . round (2) )
# ---------- Matplotlib : four basic plot types ----------
fig , ax = plt . subplots (2 , 2 , figsize =(10 , 7) )
ax [0 , 0]. plot ( df [ " Month " ] , df [ " Sales " ] , marker = " o " , label = " Sales " )
ax [0 , 0]. plot ( df [ " Month " ] , df [ " Expense " ] , marker = " s " , label = " Expense " )
ax [0 , 0]. set_title ( " Line Plot : Sales vs Expense " ) ; ax [0 , 0]. legend ()
ax [0 , 1]. bar ( df [ " Month " ] , df [ " Profit " ] , color = " seagreen " )
ax [0 , 1]. set_title ( " Bar Chart : Monthly Profit " )
ax [1 , 0]. scatter ( df [ " Sales " ] , df [ " Profit " ] , c = " crimson " , s =60)
ax [1 , 0]. set_xlabel ( " Sales " ) ; ax [1 , 0]. set_ylabel ( " Profit " )
ax [1 , 0]. set_title ( " Scatter Plot : Sales vs Profit " )
region = df . groupby ( " Region " ) [ " Sales " ]. sum ()
ax [1 , 1]. pie ( region , labels = region . index , autopct = " %1.1 f %% " ,
colors =[ " skyblue " , " salmon " ])
ax [1 , 1]. set_title ( " Pie Chart : Sales Share by Region " )
plt . tight_layout ()
plt . savefig ( " exp4_plot . png " , dpi =150)
plt . show ()