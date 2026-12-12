import numpy as np
#列行对应训练
x=np.array([[2,2,3,2],[3,3,4,3],[3,4,4,1]])
y=np.array([[2,3],[3,4],[1,2],[1,2]])
z=np.array([[2,3,4],[1,1,2]])
q=np.array([2,2,4])
print(np.dot(np.dot(np.dot(x,y),z),q))

#列行乘积训练
x=np.array([[1,2],[2,4]])
y=np.array([[1,3],[2,3]])
print(np.dot(x,y))

#感知机运算
x1,x2=2,3
w1,w2,w3=1,2,3
b=4
x=np.array([x1,x2])
y=np.array([[w1,w2],[w1,w2]])
y1,y2=np.dot(x,y)+4
print(np.dot([y1,y2],[w3,w3]))