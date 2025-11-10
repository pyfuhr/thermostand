import glob
import matplotlib.figure as fig
import matplotlib.pyplot as plt
import struct
import csv

files = list(glob.glob('*.tp'))
del files[files.index('stp.tp')]
files.sort(key=lambda x: int(x.split('.')[0]))
print(files)
processed = []
for file in files:
    with open(file, 'rb') as f:
        blob = f.read()
        for i in range(len(blob)//2):
            processed.append(struct.unpack('>h', blob[i*2:i*2+2])[0])

fig, axs = plt.subplots(1, 1)
x = [i for i in range(len(processed))]
xm = [round(i/60, 3) for i in range(len(processed))]
with open('extract_tp.csv', 'w', newline='') as f:
    f.write('time(s);time(min);temp(C)\n');
    writer = csv.writer(f, delimiter=';')
    for row in zip(x, xm, processed):
        writer.writerow(row)

axs.plot(x, processed)
axs.secondary_xaxis('top', functions=(lambda x: x / 60, lambda x: x / 60))
plt.show()

