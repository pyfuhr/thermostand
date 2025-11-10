'''
format as temp(°C), time(seconds)
25, 0
200, 1000 - будет нагреваться линейно от 25 до 200 за 1000 секунд
120, 200 
0, 1000
рабочая переменная с именем d
'''

full_profile = '''24, 1
30, 300
30, 600
250, 7200
250, 3600
100, 1
100, 10800
200, 1
200, 79200
25, 1
25, 612000
240, 1
240, 18000
25, 1
25, 7200'''
# real profile
d = '''250, 1
250, 10800
103, 1
103, 12600
200, 1
200, 93600
30, 1
30, 3600
250, 1
250, 25200'''
# fake profile
df = '''250, 1
250, 10800
100, 1
100, 12600
200, 1
200, 93600
30, 1
30, 3600
250, 1
250, 25200'''

import math
import matplotlib.pyplot as plt 

def getline(y1, x1, y2, x2):
    k = (y2-y1)/(x2-x1)
    b = y1 - k*x1
    return k, b

def f(x: int) -> int:
    return 1.2*x-0.163

def make_tp(d, f, prefix):
    d = d.replace(' ','')
    a = [list(map(int, i.split(','))) for i in d.split('\n')]
    y = []
    for i in range(1,len(a)):
        k, b = getline(f(a[i-1][0]), 0, f(a[i][0]), a[i][1])
        for j in range(a[i][1]):
            y.append(int(j*k+b))
    
    CHUNK = 4295
    CHUNK_N = math.floor(len(y)/CHUNK)
    CHUNK_M = len(y) % CHUNK
    
    for i in range(CHUNK_N):
        with open(f'prf/{prefix}{i}.tp', 'wb') as f:
            for j in range(CHUNK):
                f.write(int.to_bytes(y[i*CHUNK+j], 2, 'big'))
    with open(f'prf/{prefix}{CHUNK_N}.tp', 'wb') as f:
        for i in range(CHUNK_M):
            f.write(int.to_bytes(y[CHUNK*CHUNK_N+i], 2, 'big'))

    print(CHUNK_M, CHUNK_N)

    with open('prf/stp.tp', 'wb') as f:
        f.write(int.to_bytes(CHUNK_M, 2, 'big'))
        f.write(int.to_bytes(CHUNK_N, 2, 'big'))

def make_tpcsv(d):
    d = d.replace(' ','')
    a = [list(map(int, i.split(','))) for i in d.split('\n')]
    y = []
    for i in range(1,len(a)):
        k, b = getline(a[i-1][0], 0, a[i][0], a[i][1])
        for j in range(a[i][1]):
            y.append(int(j*k+b))
    
    CHUNK = 4295
    CHUNK_N = math.floor(len(y)/CHUNK)
    CHUNK_M = len(y) % CHUNK
    
    with open(f'prf/tp.csv', 'w') as f:
        for i in range(CHUNK_N):
            for j in range(CHUNK):
                f.write((str(y[i*CHUNK+j])+'\n')*4)
        for i in range(CHUNK_M):
            f.write((str(y[CHUNK*CHUNK_N+i])+'\n')*4)

def make_timerfile(d):
    d = d.replace(' ','')
    a = [list(map(int, i.split(','))) for i in d.split('\n')]
    print(a)

print(make_timerfile(d))
exit()
make_tpcsv(d)
make_tp(d, f, 'rp_')
make_tp(df, lambda x:x, 'fp_')
