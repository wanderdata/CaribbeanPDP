"""Build the seed files in data/seed/ from the two source files (not committed).

    python scripts/build_seed.py ET_FILE.xlsx CLUSTERS_FILE.xlsx

ET_FILE: ECLAC working file of the 2026 mapping of technology extension initiatives
(Panorama de las Políticas de Desarrollo Productivo 2026, chapter II), sheet combined_data.
CLUSTERS_FILE: export of ECLAC's platform of cluster and other productive articulation
initiatives (geo.cepal.org/dp-clusters), 1 December 2026.

Only Caribbean rows in the protocol's 16 countries are kept. From the cluster export, only
initiative-level columns are kept: names, sex, positions and contacts of individuals are dropped
(protocol section 10). The SHA-256 of each source file is printed for data/seed/README.md.
"""
import csv
import hashlib
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "data" / "seed"

ES_TO_ISO3 = {
    "Antigua y Barbuda": "ATG", "Bahamas": "BHS", "Bahamas (Las)": "BHS", "Barbados": "BRB", "Belice": "BLZ",
    "Cuba": "CUB", "Dominica": "DMA", "República Dominicana": "DOM", "Granada": "GRD", "Guyana": "GUY",
    "Haití": "HTI", "Jamaica": "JAM", "San Cristóbal y Nieves": "KNA", "Saint Kitts y Nevis": "KNA",
    "Santa Lucía": "LCA", "San Vicente y las Granadinas": "VCT", "Suriname": "SUR", "Trinidad y Tabago": "TTO",
    "Trinidad y Tobago": "TTO",
}
ET_COLS = ["pais", "programa_instrumento_iniciativa", "institucion_responsable_o_ejecutora_principal",
           "institucion_madre_o_programa_paraguas", "categoria_et", "categoria_institucion", "sector_simple",
           "objetivo_y_alcance_breve", "anio_de_inicio", "estado_actual", "presupuesto_usd_millones",
           "anio_del_presupuesto_reportado", "treated_units_number", "fuente_principal", "enlaces"]
CL_COLS = ["Nombre de la iniciativa", "¿En qué consiste la iniciativa?", "Tipo de iniciativa",
           "Tipo de institucionalidad que gestiona la iniciativa", "País", "División subnacional",
           "Principal sector o actividad económica", "Fecha de inicio",
           "La iniciativa partió por impulso de una política/programa público",
           "Nivel de la política o programa que impulsaron las iniciativas",
           "Política o programa que impulsó la iniciativa"]
PERSONAL = ["Nombre", "Sexo", "Institución de pertenencia", "Cargo o función", "Contacto",
            "Mail de contacto institucional del programa que impulsó la iniciativa"]


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read_clusters(path):
    """The platform export stores 'NaN' in numeric cells, which openpyxl rejects; read raw rows."""
    from python_calamine import CalamineWorkbook
    rows = CalamineWorkbook.from_path(str(path)).get_sheet_by_index(0).to_python(skip_empty_area=False)
    return pd.DataFrame(rows[1:], columns=rows[0])


def main(et_path, cl_path):
    SEED.mkdir(parents=True, exist_ok=True)
    et = pd.read_excel(et_path, sheet_name="combined_data")
    et = et[et["pais"].isin(ES_TO_ISO3)][ET_COLS].copy()
    et.insert(0, "iso3", et["pais"].map(ES_TO_ISO3))
    et = et.sort_values(["iso3", "programa_instrumento_iniciativa"]).reset_index(drop=True)
    et.insert(0, "seed_id", [f"ET-{i + 1:03d}" for i in range(len(et))])
    et.to_csv(SEED / "et_2026_caribbean.csv", index=False, quoting=csv.QUOTE_MINIMAL)

    cl = read_clusters(cl_path)
    assert not set(CL_COLS) & set(PERSONAL)
    cl = cl[cl["País"].isin(ES_TO_ISO3)][CL_COLS].copy()
    cl.insert(0, "iso3", cl["País"].map(ES_TO_ISO3))
    cl = cl.sort_values(["iso3", "Nombre de la iniciativa"]).reset_index(drop=True)
    cl.insert(0, "seed_id", [f"CL-{i + 1:03d}" for i in range(len(cl))])
    cl.to_csv(SEED / "clusters_2026-12-01_caribbean.csv", index=False, quoting=csv.QUOTE_MINIMAL)

    print(f"ET seeds: {len(et)} in {et['iso3'].nunique()} countries; sha256 {sha256(et_path)}")
    print(f"Cluster seeds: {len(cl)} in {cl['iso3'].nunique()} countries; sha256 {sha256(cl_path)}")
    print(et["iso3"].value_counts().to_string())
    print(cl["iso3"].value_counts().to_string())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
