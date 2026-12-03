import statistics , math
import numpy as np
from scipy import stats , optimize , integrate , linalg
import matplotlib . pyplot as plt
data = [12 , 15 , 11 , 18 , 15 , 20 , 14 , 15 , 17 , 13]
# ---------- 1. statistics module ----------
print ( " === statistics === " )
print ( " mean : " , statistics . mean ( data ) )
print ( " median : " , statistics . median ( data ) )
print ( " mode : " , statistics . mode ( data ) )
print ( " stdev : " , round ( statistics . stdev ( data ) , 4) )
print ( " quantiles ( quartiles ) : " , statistics . quantiles ( data , n =4) )
# ---------- 2. math module ----------
print ( " \ n === math === " )
print ( " sqrt (144) : " , math . sqrt (144) )
print ( " factorial (6) : " , math . factorial (6) )
print ( " log ( e ) , log10 : " , math . log ( math . e ) , math . log10 (1000) )
print ( " sin ( pi /2) : " , math . sin ( math . pi / 2) )
print ( " gcd (48 , 18) : " , math . gcd (48 , 18) )
print ( " comb (5 ,2) , perm (5 ,2) : " , math . comb (5 , 2) , math . perm (5 , 2) )
print ( " ceil (4.2) , floor (4.8) : " , math . ceil (4.2) , math . floor (4.8) )
# ---------- 3. NumPy ----------
print ( " \ n === NumPy === " )
a = np . array ([[1 , 2] , [3 , 4]])
b = np . array ([[5 , 6] , [7 , 8]])
print ( " a + b =\ n " , a + b )
print ( " a @ b ( matrix product ) =\ n " , a @ b )
print ( " transpose of a =\ n " , a . T )
print ( " np . arange (0 ,10 ,2) : " , np . arange (0 , 10 , 2) )
print ( " np . linspace (0 ,1 ,5) : " , np . linspace (0 , 1 , 5) )
r = np . arange (12) . reshape (3 , 4)
print ( " reshape (3 ,4) =\ n " , r )
print ( " column sums : " , r . sum ( axis =0) , " row means : " , r . mean ( axis =1) )
np . random . seed (42)
print ( " random ints : " , np . random . randint (1 , 100 , 5) )
# ---------- 4. SciPy ----------
print ( " \ n === SciPy === " )
print ( " det ( a ) : " , round ( linalg . det ( a ) , 4) )
print ( " inv ( a ) =\ n " , linalg . inv ( a ) )
x = linalg . solve ([[3 , 2] , [1 , 2]] , [18 , 10]) # 3 x +2 y =18 , x +2 y =10
print ( " solve 3 x +2 y =18 , x +2 y =10 ->" , x )
res = optimize . minimize_scalar ( lambda t : ( t - 3) ** 2 + 2)
print ( f " min of (t -3) ^2+2 at t = { res . x :.4 f } , value = { res . fun :.4 f } " )
area , _ = integrate . quad ( lambda t : t ** 2 , 0 , 3)
print ( " integral of t ^2 from 0 to 3 = " , round ( area , 4) )
print ( " skewness = " , round ( stats . skew ( data ) , 4) ,
" kurtosis = " , round ( stats . kurtosis ( data ) , 4) )
t_stat , p = stats . ttest_1samp ( data , 13)
print ( f " one - sample t - test ( mu =13) : t = { t_stat :.4 f } , p = { p :.4 f } " )
print ( " P ( Z < 1.96) = " , round ( stats . norm . cdf (1.96) , 4) )
# ---------- Plot : normal distribution using SciPy ----------
z = np . linspace ( -4 , 4 , 400)
plt . figure ( figsize =(7 , 3.6) )
for mu , sd in [(0 , 1) , (0 , 1.5) , (1 , 0.7) ]:
plt . plot (z , stats . norm . pdf (z , mu , sd ) , label = f " $ \\ mu$ ={ mu } , $ \\ sigma$ ={ sd } " )
plt . fill_between (z , stats . norm . pdf ( z ) , where =( z < 1.96) , alpha =0.15)
plt . title ( " Normal PDFs generated with scipy . stats . norm " )
plt . xlabel ( " x " ) ; plt . ylabel ( " f ( x ) " ) ; plt . legend () ; plt . tight_layout ()
plt . savefig ( " exp3_plot . png " , dpi =150)
plt . show ()