import csv
import pandas as pd
# ---------- Method 1: csv module ----------
header = [ " Roll " , " Name " , " Department " , " CGPA " ]
rows = [
[22102010 , " Maruf " , " CSE " , 3.72] ,
[22102011 , " Rahim " , " CSE " , 3.45] ,
[22102012 , " Karim " , " EEE " , 3.18] ,
[22102013 , " Nusrat " , " CSE " , 3.89] ,
[22102014 , " Sadia " , " EEE " , 3.56] ,
]
with open ( " students_csv . csv " , " w " , newline = " " ) as f :
writer = csv . writer ( f )
writer . writerow ( header ) # write the header row
writer . writerows ( rows ) # write all data rows
print ( " students_csv . csv written using csv module " )
# read it back with csv . reader
with open ( " students_csv . csv " , " r " ) as f :
reader = csv . reader ( f )
for line in reader :
print ( line )
# append one more row using csv . DictWriter
with open ( " students_csv . csv " , " a " , newline = " " ) as f :
writer = csv . DictWriter (f , fieldnames = header )
writer . writerow ({ " Roll " : 22102015 , " Name " : " Tanvir " ,
" Department " : " ICE " , " CGPA " : 3.27})
print ( " One row appended with DictWriter \ n " )
# ---------- Method 2: pandas module ----------
data = {
" Roll " : [22102010 , 22102011 , 22102012 , 22102013 , 22102014] ,
" Name " : [ " Maruf " , " Rahim " , " Karim " , " Nusrat " , " Sadia " ] ,
" Department " : [ " CSE " , " CSE " , " EEE " , " CSE " , " EEE " ] ,
" CGPA " : [3.72 , 3.45 , 3.18 , 3.89 , 3.56] ,
}
df = pd . DataFrame ( data )
df . to_csv ( " students_pandas . csv " , index = False )
print ( " students_pandas . csv written using pandas " )
df_read = pd . read_csv ( " students_pandas . csv " )
print ( df_read )
print ( " \ nShape of file : " , df_read . shape )
print ( " Average CGPA : " , round ( df_read [ " CGPA " ]. mean () , 3) )
print ( " Students per dept : " , df_read [ " Department " ]. value_counts () . to_dict () )
# visualise CGPA of each student
import matplotlib . pyplot as plt
plt . figure ( figsize =(6 , 3.5) )
plt . bar ( df_read [ " Name " ] , df_read [ " CGPA " ] , color = " steelblue " )
plt . ylim (0 , 4.3)
plt . ylabel ( " CGPA " ) ; plt . title ( " CGPA of Students ( from CSV file ) " )
for i , v in enumerate ( df_read [ " CGPA " ]) :
plt . text (i , v + 0.05 , f " { v :.2 f } " , ha = " center " )
plt . tight_layout ()
plt . savefig ( " exp1_plot . png " , dpi =150)
plt . show ()