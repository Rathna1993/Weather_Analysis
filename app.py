import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:\\Users\\Ashokmep\\Desktop\\Weather.csv")

print(df)

# Line chart
plt.plot(df["Day"], df["Temperature"],color="hotpink",marker="*",label="Temparature")

plt.plot(df["Rainfall"],linestyle="--",linewidth=2,marker="o" ,label="Rainfall")
plt.legend()
plt.title("Weather Report")

plt.xlabel("Day")
plt.ylabel("Temperature")

plt.show()