id_list = open("day1-idlist.txt", "r")

id_dict = {}

for line in id_list:
    id_val = line.strip()
    if not id_val:
        continue
    if id_val not in id_dict:
        id_dict[id_val] = 1
    id_dict[id_val] = id_dict.get(id_val, 0) + 1
top_three = sorted(id_dict.items(), key=lambda item: item[1], reverse=False)[:3]

for id_val, count in top_three:
    print(f"{id_val}: {count}")