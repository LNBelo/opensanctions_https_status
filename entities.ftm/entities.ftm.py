import json

def get_ids():
    ids = []
    with open("entities.ftm.json", 'r', encoding='utf-8') as lines:
        for line in lines:
            try:
                object = json.loads(line)
                if 'id' in object:
                    ids.append(object['id'])
            except json.JSONDecodeError:
                continue

    with open("output.json", 'w', encoding='utf-8') as saida:
        json.dump(ids, saida, indent=4)


def check_id(id):
    with open("output.json", 'r', encoding='utf-8') as f:
        ids = json.load(f)
        if id in ids:
            return True
        else:
            return False


with open("query.tsv") as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip()
        item, id = line.split("\t")
        status = check_id(id)
        with open("result.tsv", "a") as result:
            result.write(f"{item}\t{id}\t{status}\n")
