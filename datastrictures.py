simple_list = [1,2,3,4]

simple_list.extend([5,6,7])
print(simple_list)

del(simple_list[0])
print(simple_list)

d = {'name': 'Dima'}

print(d.items())

for k, v in d.items():
    print(k,v)

del(d['name'])
print(d)

t = (1,2,3)

print(t.index((1)))

#del(t[0]) can't delete by index
print(t)

s = {'Max', 'Ana', 'Max'}

#del(s['Max']) doesn't support item deletion
print(s)
