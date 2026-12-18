import numpy as np

consumption = np.array([4.5,5.6,8.2,9.5,1.2,3.5,3.9,5.6,5.9])

peak = np.max(consumption)
peak_hour = np.argmax(consumption)
print("Peak consumption : ", peak)
print("Peak hour consumption :",peak_hour)

print("Avg consumption : ", np.mean(consumption))
print("Variation : ", np.std(consumption))