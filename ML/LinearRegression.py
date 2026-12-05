# Simple Linear Regression: Predict Salary from Experience
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_squared_error , mean_absolute_error , r2_score
# ---------- Synthetic data : salary ( in thousand BDT ) vs experience ( years )
rng = np . random . default_rng (42)
exp_years = np . round ( rng . uniform (0 , 15 , 60) , 1)
salary = 25 + 4.5 * exp_years + rng . normal (0 , 6 , 60)
df = pd . DataFrame ({ " Experience " : exp_years , " Salary " : np . round ( salary , 1) })
print ( df . head () )
print ( " \ nCorrelation : " , round ( df [ " Experience " ]. corr ( df [ " Salary " ]) , 4) )
X = df [[ " Experience " ]]; y = df [ " Salary " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept ( b0 ) : { model . intercept_ :.4 f } " )
print ( f " Slope ( b1 ) : { model . coef_ [0]:.4 f } " )
print ( f " Equation : Salary = { model . intercept_ :.2 f } + { model . coef_ [0]:.2 f } xExperience " )
pred = model . predict ( Xte )
print ( f " \ nMAE : { mean_absolute_error ( yte , pred ) :.4 f } " )
print ( f " MSE : { mean_squared_error ( yte , pred ) :.4 f } " )
print ( f " RMSE : { np . sqrt ( mean_squared_error ( yte , pred ) ) :.4 f } " )
print ( f " R ^2 : { r2_score ( yte , pred ) :.4 f } " )
for yrs in [2 , 5 , 10]:
p = model . predict ( pd . DataFrame ({ " Experience " : [ yrs ]}) ) [0]
print ( f " Predicted salary for { yrs : >2} years experience : { p :.2 f } " )
plt . figure ( figsize =(7 , 4) )
plt . scatter ( Xtr , ytr , label = " Train " , alpha =0.7)
plt . scatter ( Xte , yte , color = " orange " , label = " Test " , alpha =0.9)
xs = np . linspace (0 , 15 , 100) . reshape ( -1 , 1)
plt . plot ( xs , model . predict ( pd . DataFrame ( xs , columns =[ " Experience " ]) ) , "r - " , label = "Regression line " )
plt . xlabel ( " Experience ( years ) " ) ; plt . ylabel ( " Salary ( thousand BDT ) " )
plt . title ( " Simple Linear Regression : Salary vs Experience " )
plt . legend () ; plt . tight_layout ()
plt . savefig ( " exp14_plot . png " , dpi =150) ; plt . show ()
