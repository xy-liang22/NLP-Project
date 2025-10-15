import json
stats = {}
info = []
with open('names.txt', 'r', encoding='UTF-8') as f:
    for line in f:
        if line[-1] == '\n':
            line = line[:-1]
        res = line.split(',')
        name, gender=res[0],res[1]
        lastname = name[0]
        assert(gender == '男' or gender == '女' or gender == '未知')
        if lastname not in stats.keys():
            stats[lastname] = {"男": 0, "女": 0}
        if gender != '未知':
            stats[lastname][gender] += 1
            info.append({'name': name, 'gender':gender})

with open('stats.json', 'w', encoding='UTF-8') as fo:
    json.dump(stats, fo, ensure_ascii=False, indent=4)

little_lastname = []

for key, num in stats.items():
    if num['男'] < 2 or num['女'] < 2:
        print(f'"{key}": {num}')
        little_lastname.append(key)

cnt = 0
with open('names_processed.txt', 'a', encoding='UTF-8') as fo:
    for person in info:
        if person['name'][0] not in little_lastname:
            fo.write(person['name'] + ',' + person['gender'] + '\n')
            cnt += 1
        if (cnt + 1) % 20000 == 0:
            print(cnt + 1)