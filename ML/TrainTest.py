import numpy as np
import pandas as pd
import matplotlib . pyplot as plt
from sklearn . datasets import load_iris
from sklearn . model_selection import train_test_split
from sklearn . tree import DecisionTreeClassifier
from sklearn . metrics import ( accuracy_score , confusion_matrix ,
classification_report , ConfusionMatrixDisplay )
iris = load_iris ()
X , y = iris . data , iris . target
print ( " Full dataset : " , X . shape , " | class counts : " , np . bincount ( y ) )
# ---------- 1. Simple random split (80% train / 20% test ) ----------
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 , random_state =42)
print ( " \ nRandom split -> train : " , Xtr . shape , " test : " , Xte . shape )
print ( " train class counts : " , np . bincount ( ytr ) ,
" test class counts : " , np . bincount ( yte ) )
# ---------- 2. Stratified split keeps class proportions ----------
Xtr , Xte , ytr , yte = train_test_split (X , y , test_size =0.2 ,
random_state =42 , stratify = y )
print ( " \ nStratified -> train : " , Xtr . shape , " test : " , Xte . shape )
print ( " train class counts : " , np . bincount ( ytr ) ,
" test class counts : " , np . bincount ( yte ) )
# ---------- 3. Train on train set , evaluate on unseen test set ----------
model = DecisionTreeClassifier ( random_state =42)
model . fit ( Xtr , ytr )
train_acc = accuracy_score ( ytr , model . predict ( Xtr ) )
test_acc = accuracy_score ( yte , model . predict ( Xte ) )
print ( f " \ nTraining accuracy : { train_acc :.4 f } " )
print ( f " Testing accuracy : { test_acc :.4 f } " )
print ( " \ nClassification report ( test set ) : " )
print ( classification_report ( yte , model . predict ( Xte ) ,
target_names = iris . target_names ) )
# ---------- 4. Why random_state matters ----------
accs = []
for seed in range (10) :
a , b , c , d = train_test_split (X , y , test_size =0.2 , random_state = seed ,
stratify = y )
accs . append ( DecisionTreeClassifier ( random_state =0) . fit (a , c ) . score (b , d ) )
print ( " Test accuracy for 10 different random_state values : " )
print ( np . round ( accs , 4) )
print ( f " Mean = { np . mean ( accs ) :.4 f } , Std = { np . std ( accs ) :.4 f } " )
# ---------- Visualisation ----------
fig , ax = plt . subplots (1 , 2 , figsize =(11 , 4) )
idx = np . arange (3) ; w = 0.35
ax [0]. bar ( idx - w /2 , np . bincount ( ytr ) , w , label = " Train (120) " )
ax [0]. bar ( idx + w /2 , np . bincount ( yte ) , w , label = " Test (30) " )
ax [0]. set_xticks ( idx ) ; ax [0]. set_xticklabels ( iris . target_names )
ax [0]. set_title ( " Stratified 80/20 Split : Class Counts " ) ; ax [0]. legend ()
ConfusionMatrixDisplay ( confusion_matrix ( yte , model . predict ( Xte ) ) ,
display_labels = iris . target_names ) . plot ( ax = ax [1] ,
cmap = " Blues " , colorbar = False )
ax [1]. set_title ( " Confusion Matrix on Test Set " )
plt . tight_layout ()
plt . savefig ( " exp12_plot . png " , dpi =150)
plt . show ()