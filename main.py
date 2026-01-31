import pandas as pd
import numpy as np
exam_data={"name":["arjun","bobby","ciara","david","elon","faraz","gabriel","hennry","ian","jack"],"score":[12.5,9,16.5,np.nan,9,20,14.5,np.nan,8,19],"attempts":[1,2,1,2,1,3,3,2,1,1],"qualify":["yes","no","yes","no","yes","no","yes","no","yes","no"]}
lable=["Student1","Student2","Student3","Student4","Student5","Student6","Student7","Student8","Student9","Student10"]
df=pd.DataFrame(exam_data)
dfwl=pd.DataFrame(exam_data,index=lable)
print(df)
print(df.info())
print(dfwl)
print(dfwl.info())