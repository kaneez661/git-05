import csv
with open("weather.csv","r")as f:
    reader=csv.DictReader(f)
    data={}
    for row in readers:
        for key in row:
            if key not in data:
                data[key]=[]
            data[key].append(row[key])
print("columns available:",list(data.keys()))
col=input("Enter column name:")
if col in data and col!="city":
    values=[float(v)for v in data[col]]
    print("Maximum",col,"=",max(values))
    print("Minimum",col,"=",min(value))
    print("Average",col,"=",sum(values)/len(values))
else:
    print("Invaild column name")
