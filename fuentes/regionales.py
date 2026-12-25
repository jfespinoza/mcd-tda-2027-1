"""Convierte las copias documentadas de los CSV en series para el navegador."""
import csv
from datetime import date, timedelta
import hashlib
from pathlib import Path

DATA=Path(__file__).resolve().parent.parent/"docs"/"datos"


def rows(file):
    path=DATA/(file+".csv")
    ficha=DATA/("procedencia.txt" if file=="golfo" else file+".txt")
    assert hashlib.sha256(path.read_bytes().replace(b"\r\n",b"\n")).hexdigest()==ficha.read_text(encoding="utf-8").strip().splitlines()[-1],file
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def regionales():
    usgs=[[a["id"],float(a["longitude"]),float(a["latitude"]),float(a["depth"]),float(a["mag"])] for a in rows("golfo")]
    municipios=[[a["cvegeo"],a["cabecera"],float(a["longitud"]),float(a["latitud"]),
                 int(a["pob_loc_2020"]),int(a["pob_mun_2020"])] for a in rows("cabeceras")]
    days=rows("temperatura")
    monthly={}
    for i,row in enumerate(days):
        dt=date.fromisoformat(row["fecha_LST"])
        assert dt==date(2010,1,1)+timedelta(days=i)
        values=[float(row[k]) for k in ["T2M","T2M_MAX","T2M_MIN"]]
        assert -999 not in values and values[2]<=values[0]<=values[1]
        monthly.setdefault(dt.strftime("%Y-%m"),[]).append(values)
    temp=[[month,*[sum(x)/len(x) for x in zip(*values,strict=True)]] for month,values in monthly.items()]
    assert len(days)==5844 and len(temp)==192 and len(municipios)==72 and len(usgs)==158
    return {"golfo":usgs,"cabeceras":municipios,"temperatura":temp}
