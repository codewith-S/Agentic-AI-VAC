import wikipedia
inp = input("\nEnter Keyword to search: ")
results = wikipedia.search(inp)
print("-----Available Results-----")
count = 1
# This is used for list format 
for x in results:
    print("=>",count,x)
    count=count+1
opt = int(input("\nEnter your option: "))
key=results[3]  

res2=wikipedia.summary(results[opt-1],sentences=5)
print (res2)