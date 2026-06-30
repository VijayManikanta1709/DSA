import threading
import time
def f1(name):
    if name=="A":
        for i in range(0,100,2):
            print(i)
            time.sleep(1)
    else:
        for i in range(1,100,2):
            print(i)
            time.sleep(1)
t1=threading.Thread(target=f1,args=("A",))
t2=threading.Thread(target=f1,args=("B",))
t1.start()
t2.start()
t1.join()
t2.join()
