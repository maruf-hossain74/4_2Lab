# Linear Regression: Predict House Price
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_squared_error , r2_score
# ---------- Synthetic house data : price ( lakh BDT ) from area ( sq ft ) ----------
rng = np . random . default_rng (7)
area = rng . integers (600 , 3200 , 120)
price = 8 + 0.035 * area + rng . normal (0 , 12 , 120)
df = pd . DataFrame ({ " Area " : area , " Price " : np . round ( price , 1) })
print ( df . describe () . round (2) )
2
X = df [[ " Area " ]]; y = df [ " Price " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.25 , random_state =1)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept : { model . intercept_ :.4 f } " )
print ( f " Coefficient ( price per sq ft ) : { model . coef_ [0]:.5 f } " )
pred_tr , pred = model . predict ( Xtr ) , model . predict ( Xte )
print ( f " \ nTrain R ^2 : { r2_score ( ytr , pred_tr ) :.4 f } " )
print ( f " Test R ^2 : { r2_score ( yte , pred ) :.4 f } " )
print ( f " Test RMSE : { np . sqrt ( mean_squared_error ( yte , pred ) ) :.4 f } lakh BDT " )
for a in [900 , 1500 , 2500]:
p = model . predict ( pd . DataFrame ({ " Area " : [ a ]}) ) [0]
print ( f " Predicted price for { a } sq ft : { p :.2 f } lakh " )
resid = yte - pred
print ( f " \ nMean residual : { resid . mean () :.4 f } Std of residual : { resid . std () :.4 f } " )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. scatter ( Xte , yte , label = " Actual " , alpha =0.7)
xs = pd . DataFrame ({ " Area " : np . linspace (600 , 3200 , 50) })
ax [0]. plot ( xs [ " Area " ] , model . predict ( xs ) , "r - " , label = " Fitted line " )
ax [0]. set_xlabel ( " Area ( sq ft ) " ) ; ax [0]. set_ylabel ( " Price ( lakh BDT ) " )
ax [0]. set_title ( " House Price vs Area ( test data ) " ) ; ax [0]. legend ()
ax [1]. scatter ( pred , resid , alpha =0.7 , color = " purple " )
ax [1]. axhline (0 , color = " k " , ls = " --" )
ax [1]. set_xlabel ( " Predicted price " ) ; ax [1]. set_ylabel ( " Residual " )
ax [1]. set_title ( " Residual Plot " )
plt . tight_layout () ; plt . savefig ( " exp15_plot . png " , dpi =150) ; plt . show ()
