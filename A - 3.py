l1 = ["Samarsh","Max","Leclerc"]
l2 = [12,34,56]
r = list(zip(l1,l2))
print(r)

r2 = list(zip(l1,l2[::-1]))
print(r2)