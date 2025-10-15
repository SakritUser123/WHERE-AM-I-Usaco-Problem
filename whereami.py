text = 'AAAA'
n = 4 # length of text 
values = []
for i in range(len(text)):
    print("gunii")
    val = str(text[i])
    while i+1 < n:
        # find i in subsring
        
        i = i+1
        subs = text[i:len(text)]
        
        
        if val in subs:
            print(val)
            val += (text[i])
        # if everything i same the answer is length - 1
        else:
            values.append(len(val))
            print(values)
            break
print(max(values))    
