"""Ejecuta los cuadernos en directorios temporales independientes, sin modificar el original."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import tempfile
import time
from zipfile import ZipFile

import nbformat
from nbclient import NotebookClient
from traitlets.config import Config

DOCS=Path(__file__).resolve().parents[1]/"docs"
def execute(path):
    start=time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="tda-lab-") as temp:
        home=Path(temp)
        # La copia del CSV reproduce el directorio del alumno sin acceso a archivos personales.
        for csv_path in (path.parent.parent/"datos").glob("*.csv"):
            shutil.copyfile(csv_path,home/csv_path.name)
        nb=nbformat.read(path,as_version=4)
        nbformat.validate(nb)
        config=Config()
        if os.name=="posix":
            config.KernelManager.transport="ipc"
            config.KernelManager.ip=str(home/"laboratorio")
        client=NotebookClient(nb,kernel_name="python3",timeout=180,allow_errors=False,config=config)
        client.execute(cwd=temp)
        plots=0
        for cell in nb.cells:
            if cell.cell_type=="code":
                assert cell.execution_count is not None
                for o in cell.outputs:
                    if o.output_type=="error": raise AssertionError(o.ename)
                    if "image/png" in o.get("data",{}): plots+=1
        assert plots>0, f"No se encontró la figura de {path.name}"
        print(f"{path.name} · {plots} figuras · {time.perf_counter()-start:.1f} s",flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("numbers",nargs="*")
    p.add_argument("-j","--jobs",type=int,default=2)
    p.add_argument("--paquete",action="store_true",help="Ejecutar la copia distribuida de las prácticas.")
    args=p.parse_args()
    home=DOCS
    if args.paquete:
        folder=tempfile.TemporaryDirectory()
        with ZipFile(DOCS/"materiales/laboratorios-tda.zip") as z:
            assert all(f.startswith("laboratorios-tda/") and ".." not in Path(f).parts for f in z.namelist())
            z.extractall(folder.name)
        home=Path(folder.name)/"laboratorios-tda"
    selection=sorted(x for x in (home/"cuadernos").glob("*.ipynb") if not args.numbers or x.name[:2] in args.numbers)
    if not selection:raise SystemExit("Sin cuadernos para ejecutar")
    for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"]:os.environ[key]="1"
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(execute,selection))
    if args.paquete:folder.cleanup()
    print(len(selection),"cuadernos ejecutados de principio a fin.")
