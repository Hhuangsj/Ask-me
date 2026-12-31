"""Optional network check. Send only fixed public identifiers, no plugin calls."""
import json
from datetime import datetime, timezone
from urllib.request import Request, urlopen


def lookup(url):
    print(datetime.now(timezone.utc).isoformat(), url, flush=True)
    request = Request(url, headers={"Accept": "application/json"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def main():
    article = lookup(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
        "?db=pubmed&id=31452104&retmode=json"
    )["result"]["31452104"]
    if article["uid"] != "31452104" or "Molegro Virtual Docker" not in article["title"]:
        raise ValueError("Unexpected PubMed record")
    print("PubMed", article["uid"], article["title"])

    compound = lookup(
        "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/2244/property/InChIKey/JSON"
    )["PropertyTable"]["Properties"][0]
    molecule = lookup("https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL25.json")
    key = compound["InChIKey"]
    if (compound["CID"] != 2244 or molecule["molecule_chembl_id"] != "CHEMBL25"
            or key != "BSYNRYMUTXBXSQ-UHFFFAOYSA-N"
            or key != molecule["molecule_structures"]["standard_inchi_key"]):
        raise ValueError("Unexpected identifiers or structure mismatch")
    print("PubChem CID 2244 and ChEMBL CHEMBL25", key)


if __name__ == "__main__":
    main()
