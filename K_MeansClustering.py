import pandas as pd
import tkinter as tk
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.cluster import KMeans

data = pd.read_csv("mobile_usage.csv")

le1=LabelEncoder()
data["Device Model"]=le1.fit_transform(data["Device Model"])

le2=LabelEncoder()
data["Operating System"]=le2.fit_transform(data["Operating System"])

le3=LabelEncoder()
data["Gender"]=le3.fit_transform(data["Gender"])

data=data.drop(["User ID"],axis=1)

X=data.drop(["Battery Drain (mAh/day)"],axis=1)

scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)

model=KMeans(n_clusters=3)
model.fit(X_scaled)

def cluster():
    try:
        values=[
            float(device.get()),
            float(os.get()),
            float(app.get()),
            float(screen.get()),
            float(apps.get()),
            float(data_use.get()),
            float(age.get()),
            float(gender.get()),
            float(behavior.get())
        ]

        values=scaler.transform([values])
        result=model.predict(values)

        output.config(text=f"Cluster Group: {result[0]}\n0 = Low Usage | 1 = Moderate Usage | 2 = Heavy Usage")

    except:
        output.config(text="Enter valid numeric values")

# ======================
# UI
# ======================

root=tk.Tk()
root.title("K-Means Clustering - Smartphone Usage")
root.geometry("520x620")
root.configure(bg="#f4f6f7")

title=tk.Label(root,
               text="Smartphone Usage Pattern Clustering",
               font=("Arial",18,"bold"),
               bg="#f4f6f7")
title.pack(pady=10)

label_font=("Arial",12)

tk.Label(root,text="Device Model (0=Pixel5, 1=OnePlus9, 2=Mi11, 3=iPhone12, 4=S21)",
         font=label_font,bg="#f4f6f7").pack()
device=tk.Entry(root,font=label_font,width=25)
device.pack(pady=3)

tk.Label(root,text="Operating System (0=Android, 1=iOS)",
         font=label_font,bg="#f4f6f7").pack()
os=tk.Entry(root,font=label_font,width=25)
os.pack(pady=3)

tk.Label(root,text="App Usage Time (minutes/day)",
         font=label_font,bg="#f4f6f7").pack()
app=tk.Entry(root,font=label_font,width=25)
app.pack(pady=3)

tk.Label(root,text="Screen On Time (hours/day)",
         font=label_font,bg="#f4f6f7").pack()
screen=tk.Entry(root,font=label_font,width=25)
screen.pack(pady=3)

tk.Label(root,text="Number of Apps Installed",
         font=label_font,bg="#f4f6f7").pack()
apps=tk.Entry(root,font=label_font,width=25)
apps.pack(pady=3)

tk.Label(root,text="Data Usage (MB/day)",
         font=label_font,bg="#f4f6f7").pack()
data_use=tk.Entry(root,font=label_font,width=25)
data_use.pack(pady=3)

tk.Label(root,text="Age",
         font=label_font,bg="#f4f6f7").pack()
age=tk.Entry(root,font=label_font,width=25)
age.pack(pady=3)

tk.Label(root,text="Gender (0=Female, 1=Male)",
         font=label_font,bg="#f4f6f7").pack()
gender=tk.Entry(root,font=label_font,width=25)
gender.pack(pady=3)

tk.Label(root,text="User Behavior Class (1=Very Low, 2=Low, 3=Moderate, 4=High, 5=Very High)",
         font=label_font,bg="#f4f6f7").pack()
behavior=tk.Entry(root,font=label_font,width=25)
behavior.pack(pady=3)

tk.Button(root,
          text="Find Usage Cluster",
          font=("Arial",13,"bold"),
          bg="#2980b9",
          fg="white",
          command=cluster).pack(pady=15)

output=tk.Label(root,
                text="",
                font=("Arial",14,"bold"),
                bg="#f4f6f7")
output.pack(pady=10)

root.mainloop()