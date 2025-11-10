import matplotlib.figure as fig
import matplotlib.pyplot as plt
import struct
import csv

processed = [[] for i in range(6)]

with open('5.dt', 'rb') as f:
        blob = f.read()
        for i in range(0, len(blob), 12):
            for index, d in enumerate(struct.unpack('>6h', blob[i:i+12])):
                processed[index].append(d)

fig, axs = plt.subplots(1, 1)
x = [i for i in range(len(processed[0]))]
xm = [round(i/2, 3) for i in range(len(processed[0]))]
lg = ['камерa', 'образец', 'кольцевой', 'плоский', 'парогенератор', 'установка']
header = ['time(s)','time(min)']+lg

with open('extract_data.csv', 'w', newline='') as f:
    f.write(';'.join(header)+'\n')
    writer = csv.writer(f, delimiter=';')
    for row in zip(x, xm, *processed):
        writer.writerow(row)

for i in range(6):
    axs.plot(xm, processed[i])
axs.legend(lg)
axs.secondary_xaxis('top', functions=(lambda x: x / 60, lambda x: x / 60))
plt.show()
