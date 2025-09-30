



def expanded_form(num:int)->str:
    st=str(num)
    length = len(st)-1
    res=[]
    for i, ch in enumerate(st):
        if ch != '0':
            res.append(ch+'0'*(length-i))
    return ' + '.join(res) + f' = {st}'

print(expanded_form(30405))

# python task2_3.py