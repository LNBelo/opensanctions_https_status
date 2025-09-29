import requests

def get_status(url):
    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        return response.status_code
    except Exception as e:
        return "Request Error"

with open("query.tsv") as file:
    lines = file.readlines()

    lote = input("Indique o número do lote atual (e.q 001): ")
    with open(f"openrefine/lote{lote}-opensanctions.tsv", "w") as f:
            f.write("item\tid\tstatus\n")

    with open("log.tsv") as f:
        i = len(f.readlines())

    for line in range(i, len(lines)):
        line = lines[line].strip()
        item, id = line.split("\t")
        url = "https://www.opensanctions.org/entities/" + id
        status = get_status(url)
        
        with open("log.tsv", "a") as f:
            f.write(f"{item}\t{id}\t{status}\n")
        
        if(status == 404):
            item = item.replace("http://www.wikidata.org/entity/", "")
            with open(f"openrefine/lote{lote}-opensanctions.tsv", "a") as f:
                f.write(f"{item}\t{id}\t{status}\n")
        
        print(f"Obtive o status da linha {i} de {len(lines)}")
        i += 1

