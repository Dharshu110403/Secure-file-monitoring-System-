import pandas as pd


df = pd.read_csv("vin_data_1000.csv")

for data in df["vin_data"]:

   
    pa = data.split("_")

   
    vin = pa[0].split("=")[1]
    date = pa[1]
    time = pa[2]

   
    print("VIN :", vin)
    print("DATE :", date)
    print("TIME :", time)
    print("----------------------")