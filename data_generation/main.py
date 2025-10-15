import json
import random
import os

def initrelation():
    with open('relation.json', 'r', encoding='UTF-8') as f:
        j=json.load(f)
        # return j
        relation_cls = []
        for i in range(13):
            relation_cls.append([])
        for item in list(j.items()):
            relation_cls[item[0].count(',')].append(item)
        return relation_cls

def initnames():
    with open('names_processed.txt', 'r', encoding='UTF-8') as f:
        mnames=[]
        fnames=[]
        lastname_dict = {}
        for line in f:
            if line[-1]=='\n':
                line=line[:-1]
            res=line.split(',')
            name,gender=res[0],res[1]
            assert(gender=='男' or gender=='女' or gender=='未知')
            if name[0] not in lastname_dict.keys():
                lastname_dict[name[0]] = {'male': [], 'female': []}
            if gender=='男':
                mnames.append(name)
                lastname_dict[name[0]]['male'].append(name)
            if gender=='女':
                fnames.append(name)
                lastname_dict[name[0]]['female'].append(name)
            
        return mnames,fnames, lastname_dict

def descibe(relation,mnames,fnames,lastname_dict):
    descriptor={
        'f':['父亲','爸爸','爹'],
        'm':['母亲','妈妈','娘'],
        's':['儿子'],
        'd':['女儿'],
        'h':['丈夫','老公','先生'],
        'w':['妻子','老婆','太太'],
        'ob':['哥哥','哥','兄长',],
        'os':['姐姐','姐'],
        'lb':['弟弟','弟'],
        'ls':['妹妹','妹'],
        'xb':['兄弟'],
        'xs':['姐妹','姊妹'],
    }
    r=relation.split(',')
    for v in r:
        assert(v in descriptor.keys()), f"{v} not in descriptor.keys()"
    names=[]
    gender=[]#m:0,f:1
    mygender=random.choice([0,1])
    if mygender==0:
        names.append(random.choice(mnames))
    else:
        names.append(random.choice(fnames))
    gender.append(mygender)
    for v in r:
        samelastname=True
        if v in ['m','h','w']:
            samelastname=False
        if gender[-1]==1 and v in ['s','d']:
            samelastname=False
        if v in ['f','s','h','ob','lb','xb']:
            dataset=mnames
            gender.append(0)
        if v in ['m','d','w','os','ls','xs']:
            dataset=fnames
            gender.append(1)
        if samelastname:
            g = 'male' if gender[-1] == 0 else 'female'
            valid = lastname_dict[names[-1][0]][g]
            # valid=[ele for ele in dataset if ele[0]==names[-1][0]]
            names.append(random.choice(valid))
        else:
            names.append(random.choice(dataset))
    res=""
    for i in range(len(r)):
        sentence=[
            f"%s是%s的%s" % (names[i+1],names[i],random.choice(descriptor[r[i]])),
            f"%s的%s是%s" % (names[i],random.choice(descriptor[r[i]]),names[i+1]),
            f"%s叫%s%s" % (names[i],names[i+1],random.choice(descriptor[r[i]])),
        ]
        res+=random.choice(sentence)
        if i!=len(r)-1:
            res+='，'
    question=[
        "。那么%s是%s的？" % (names[-1],names[0]),
        "。则%s是%s的？" % (names[-1],names[0]),
        "。%s是%s的？" % (names[-1],names[0]),
        "。那么%s是%s的什么？" % (names[-1],names[0]),
        "。则%s是%s的什么？" % (names[-1],names[0]),
        "。%s是%s的什么？" % (names[-1],names[0]),
        "。那么%s应该叫%s？" % (names[0],names[-1]),
        "。则%s应该叫%s？" % (names[0],names[-1]),
        "。%s应该叫%s？" % (names[0],names[-1]),
        "。那么%s应该叫%s什么？" % (names[0],names[-1]),
        "。则%s应该叫%s什么？" % (names[0],names[-1]),
        "。%s应该叫%s什么？" % (names[0],names[-1]),
    ]
    res+=random.choice(question)
    # print(res)
    return res

def sampledata(relation,mnames,fnames,lastname_dict, a=1,b=1):
    # r=random.choice(list(relation.items()))
    # while r[0][0]=='0' or r[0][0]=='1' or r[0].find('&')!=-1 or r[0].count(',')>1 or r[0].count(',')<1: # change the last number to limit the depth
    #     r=random.choice(list(relation.items()))
    d = random.randint(a, b)
    r = random.choice(relation[d])
    while r[0][0] == '0' or r[0][0] == '1' or r[0].find('&')!=-1:
        r = random.choice(relation[d])
    assert r[0].count(',') == d, f"{r[0]} doesn't have correct depth"
    input=descibe(r[0],mnames,fnames,lastname_dict)
    output=r[1]
    return {"input":input,"output":output}

def generate(num,relation,mnames,fnames,lastname_dict,a=1,b=1,tofile=None):
    data = []
    for i in range(num):
        if tofile is None:
            print(sampledata(relation,mnames,lastname_dict,fnames,a,b))
        else:
            data.append(sampledata(relation, mnames, fnames, lastname_dict, a, b))
            # with open(tofile,'a',encoding='UTF-8') as f:
            #     f.write(str(sampledata(relation,mnames,fnames))+'\n')
        # if (i+1) % 200 == 0:
        #     print(i + 1)
    with open(tofile, 'w', encoding='UTF-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    # print(data)


relation=initrelation()
mnames,fnames, lastname_dict=initnames()

# generate(10,relation,mnames,fnames,"data.txt")
# size = 50000 # train
# for a in range(1, 4):
#     for b in range(a, 4):
#         filename = os.path.join("Data_large", f"train_{size}_{a}_{b}.json")
#         print(filename)
#         generate(size,relation,mnames,fnames,lastname_dict,a,b,filename)

size = 1000 # validation
for a in range(1, 4):
    for b in range(a, 4):
        filename = os.path.join("Data_large", f"val_{size}_{a}_{b}.json")
        print(filename)
        generate(size,relation,mnames,fnames,lastname_dict,a,b,filename)

# size = 10000 # test
# for a in range(1, 4):
#     for b in range(a, 4):
#         filename = os.path.join("Data_large", f"test_{size}_{a}_{b}.json")
#         print(filename)
#         generate(size,relation,mnames,fnames,lastname_dict,a,b,filename)