#Sales analysis case-study

import numpy as np

#row represents product and column represents the days
sales = np.array([
    [100,150,130,160,180],
    [90,67,78,94,98],
    [200,167,245,189,201]
])
products = np.array(["Laptop","Headphone","Mobile"])

#total sales per product
tot_sales = sales.sum(axis=1)
print("Total sales :",tot_sales)

#total sales per day
dtot_sales =sales.sum(axis=0)
print("Total sales per day :",dtot_sales)

#average sales per day
day_avg = sales.mean(axis=0)
print("Average daily sale : ",day_avg)

#best selling product
print("Best selling product :",products[np.argmax(tot_sales)])
#argmax() - index of the maximum argument