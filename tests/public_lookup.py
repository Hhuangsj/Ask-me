"""Optional read-only public checks using fixed identifiers. No local data is sent."""
import json
import sys
from datetime import datetime, timezone
from urllib.request import Request, urlopen


def lookup(url):
    request = Request(url, headers={"Accept": "application/json"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


KEY = "BSYNRYMUTXBXSQ-UHFFFAOYSA-N"
CHECKS = [
    ("PubMed", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
     "?db=pubmed&id=31452104&retmode=json",
     lambda d: (d["result"]["31452104"]["uid"], d["result"]["31452104"]["title"]),
     ("31452104", "Molegro Virtual Docker for Docking.")),
    ("PubChem", "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/2244/property/InChIKey/JSON",
     lambda d: (d["PropertyTable"]["Properties"][0]["CID"],
                d["PropertyTable"]["Properties"][0]["InChIKey"]), (2244, KEY)),
    ("ChEMBL", "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL25.json",
     lambda d: (d["molecule_chembl_id"], d["molecule_structures"]["standard_inchi_key"]),
     ("CHEMBL25", KEY)),
    ("UniProt", "https://rest.uniprot.org/uniprotkb/P05067.json",
     lambda d: (d["primaryAccession"], d["genes"][0]["geneName"]["value"]), ("P05067", "APP")),
    ("Ensembl", "https://rest.ensembl.org/lookup/id/ENSG00000142192?content-type=application/json",
     lambda d: (d["id"], d["display_name"]), ("ENSG00000142192", "APP")),
    ("RCSB PDB", "https://data.rcsb.org/rest/v1/core/entry/4HHB",
     lambda d: (d["rcsb_id"], d["exptl"][0]["method"]), ("4HHB", "X-RAY DIFFRACTION")),
    ("ClinicalTrials.gov", "https://clinicaltrials.gov/api/v2/studies/NCT04280705",
     lambda d: d["protocolSection"]["identificationModule"]["nctId"], "NCT04280705"),
]


def main(fetch=lookup):
    failed = False
    for name, url, extract, expected in CHECKS:
        print(datetime.now(timezone.utc).isoformat(), name, url, flush=True)
        try:
            actual = extract(fetch(url))
            if actual != expected:
                raise ValueError("unexpected record")
        except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
            print("UNVERIFIED", name, type(exc).__name__)
            failed = True
            continue
        print("VERIFIED", name, actual)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
