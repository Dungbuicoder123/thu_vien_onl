fi = open("D:/code/inp.inp",'r')
fo = open("D:/code/out.out",'w')

inta = [int(x)for x in fi.readline().split()]
print(inta, file = fo)

fi.close()
fo.close()