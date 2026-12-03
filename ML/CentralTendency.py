import statistics as st
import numpy as np
from collections import Counter
import matplotlib . pyplot as plt
# marks obtained by 15 students
marks = [72 , 85 , 64 , 85 , 90 , 58 , 77 , 85 , 69 , 74 , 90 , 62 , 81 , 77 , 70]
n = len ( marks )
# ---------- Manual computation ----------
mean = sum ( marks ) / n
s = sorted ( marks )
median = ( s [ n //2] if n % 2 == 1 else ( s [ n //2 - 1] + s [ n //2]) / 2)
freq = Counter ( marks )
max_f = max ( freq . values () )
mode = [ k for k , v in freq . items () if v == max_f ]
pop_var = sum (( x - mean ) ** 2 for x in marks ) / n # population
samp_var = sum (( x - mean ) ** 2 for x in marks ) / ( n - 1) # sample
pop_std , samp_std = pop_var ** 0.5 , samp_var ** 0.5
print ( " Data : " , marks )
print ( " Sorted : " , s )
print ( " \n - - - Manual Computation ---" )
print ( f " Mean : { mean :.4 f } " )
print ( f " Median : { median } " )
print ( f " Mode : { mode } ( frequency = { max_f }) " )
print ( f " Population Variance : { pop_var :.4 f } " )
print ( f " Sample Variance : { samp_var :.4 f } " )
print ( f " Population Std . Dev . : { pop_std :.4 f } " )
print ( f " Sample Std . Dev . : { samp_std :.4 f } " )
# ---------- Verification with statistics module ----------
print ( " \n - - - statistics module ---" )
print ( f " Mean ={ st . mean ( marks ) :.4 f } Median ={ st . median ( marks ) } Mode ={ st . mode ( marks ) } " )
print ( f " pvariance ={ st . pvariance ( marks ) :.4 f } variance ={ st . variance ( marks ) :.4 f } " )
print ( f " pstdev ={ st . pstdev ( marks ) :.4 f } stdev ={ st . stdev ( marks ) :.4 f } " )
# ---------- Verification with NumPy ----------
a = np . array ( marks )
print ( " \n - - - NumPy ---" )
print ( f " Mean ={ np . mean ( a ) :.4 f } Median ={ np . median ( a ) } " )
print ( f " var ( ddof =0) ={ np . var ( a ) :.4 f } var ( ddof =1) ={ np . var (a , ddof =1) :.4 f } " )
print ( f " std ( ddof =0) ={ np . std ( a ) :.4 f } std ( ddof =1) ={ np . std (a , ddof =1) :.4 f } " )
print ( f " Range = { a . max () - a . min () } " )
# ---------- Visualisation ----------
plt . figure ( figsize =(7 , 3.8) )
plt . hist ( marks , bins =7 , color = " lightsteelblue " , edgecolor = " black " )
plt . axvline ( mean , color = " red " , ls = " --" , label = f " Mean = { mean :.2 f } " )
plt . axvline ( median , color = " green " , ls = " -" , label = f " Median = { median } " )
plt . axvline ( mode [0] , color = " purple " , ls = " : " , lw =2 , label = f " Mode = { mode [0]} " )
plt . axvspan ( mean - samp_std , mean + samp_std , color = " orange " , alpha =0.15 ,
label = f " Mean $ \\ pm$ 1 SD ({ samp_std :.2 f }) " )
plt . xlabel ( " Marks " ) ; plt . ylabel ( " Frequency " )
plt . title ( " Distribution of Marks with Central Tendency and Dispersion " )
plt . legend ( fontsize =8) ; plt . tight_layout ()
plt . savefig ( " exp2_plot . png " , dpi =150)
plt . show ()