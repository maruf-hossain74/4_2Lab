# Multiple Regression: Predict Student Exam Score
import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . linear_model import LinearRegression
from sklearn . model_selection import train_test_split
from sklearn . metrics import mean_absolute_error , r2_score
pd . set_option ( " display . width " , 100)
rng = np . random . default_rng (3)
n = 150
study = np . round ( rng . uniform (1 , 10 , n ) , 1) # hours / day
attend = np . round ( rng . uniform (50 , 100 , n ) , 0) # attendance %
sleep = np . round ( rng . uniform (4 , 9 , n ) , 1) # hours / night
score = 5 + 4.0* study + 0.25* attend + 1.5* sleep + rng . normal (0 , 4 , n )
df = pd . DataFrame ({ " StudyHours " : study , " Attendance " : attend , " SleepHours " : sleep , " Score " : np . clip ( np . round ( score , 1) , 0 , 100) })
print ( df . head () )
print ( " \ nCorrelation with Score :\ n " , df . corr () [ " Score " ]. drop ( " Score " ) . round (3) )
X = df [[ " StudyHours " , " Attendance " , " SleepHours " ]]; y = df [ " Score " ]
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42)
model = LinearRegression () . fit ( Xtr , ytr )
print ( f " \ nIntercept : { model . intercept_ :.4 f } " )
for f , c in zip ( X . columns , model . coef_ ) :
print ( f " coef [{ f : <10}] = { c :.4 f } " )
pred = model . predict ( Xte )
n_te , k = len ( yte ) , X . shape [1]
r2 = r2_score ( yte , pred )
adj = 1 - (1 - r2 ) * ( n_te - 1) / ( n_te - k - 1)
print ( f " \ nTest R ^2 : { r2 :.4 f } " )
print ( f " Adjusted R ^2 : { adj :.4 f } " )
print ( f " MAE : { mean_absolute_error ( yte , pred ) :.4 f } " )
new = pd . DataFrame ({ " StudyHours " : [6] , " Attendance " : [85] , " SleepHours " : [7]})
print ( f " \ nPredicted score (6 h study , 85% attendance , 7 h sleep ) : { model . predict ( new ) [0]:.2 f } " )
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
ax [0]. scatter ( yte , pred , alpha =0.7)
lim = [ yte . min () , yte . max () ]
ax [0]. plot ( lim , lim , "r - - " ) ; ax [0]. set_xlabel ( " Actual score " ) ; ax [0]. set_ylabel ( "
Predicted score " )
ax [0]. set_title ( " Actual vs Predicted Exam Score " )
ax [1]. barh ( X . columns , model . coef_ , color = " teal " )
ax [1]. set_title ( " Regression Coefficients " ) ; ax [1]. set_xlabel ( " Score change per unit " )
plt . tight_layout () ; plt . savefig ( " exp16_plot . png " , dpi =150) ; plt . show ()
