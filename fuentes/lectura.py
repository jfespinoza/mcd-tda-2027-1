"""Lee las unidades, preguntas para conversar, láminas y páginas de consulta."""
import re
from pathlib import Path
from types import SimpleNamespace as NS

from catalogo import LABS

DIR=Path(__file__).resolve().parent/"contenido"


def blocks(slug):
    source=(DIR/f"{slug}.md").read_text(encoding="utf-8")
    chunks=re.split(r"^## +",source,flags=re.M)
    assert not chunks.pop(0).strip(), slug
    for chunk in chunks:
        header,_,content=chunk.partition("\n")
        yield [s.strip() for s in header.split("|")],content.strip()


def sections(slug):
    result=[]
    for header,body in blocks(slug):
        key,name,*addons=header
        assert re.fullmatch("[a-z][a-z0-9-]*",key),key
        assert all(s.id!=key for s in result),key
        lab=addons[0] if addons else None
        assert len(addons)<=1 and (lab is None or lab in LABS),header
        result.append(NS(id=key,name=name,body=body,lab=lab))
    return result


def verbal(label):
    """Nombre accesible para respuestas constituidas por una única expresión."""
    if not re.fullmatch(r"\$[^$]+\$", label):
        return None
    expr = label[1:-1]
    if re.fullmatch(r"\d+(\.\d+)?", expr):
        return expr
    return {
        "[4,5)": "De 4 incluido a 5 excluido",
        "[3,5)": "De 3 incluido a 5 excluido",
        "[4,5]": "De 4 a 5, ambos incluidos",
        r"4/\sqrt3": "4 dividido entre raíz de 3",
        r"2/\sqrt3": "2 dividido entre raíz de 3",
    }[expr]


def questions():
    result={}
    for (unit,),body in blocks("preguntas"):
        quiz=[]
        *questions,transfer=body.split("\n\n")
        for question in questions:
            stem,*rows=question.strip().splitlines()
            options=[]
            for row in rows:
                label,why=row[1:].strip().split(" :: ")
                assert row[0] in "+-"
                options.append(NS(text=label,verbal=verbal(label),correct=row[0]=="+",reason=why))
            assert len(options)>=3 and sum(item.correct for item in options)==1,stem
            quiz.append(NS(question=stem,options=options))
        result[unit]=(quiz,transfer)
    return result


def deck(unit):
    slides=[]
    for (kind,name),body in blocks("aula/"+unit.id):
        lab=pic=None
        if body.startswith("~"):
            first,_,body=body.partition("\n")
            pic=first[1:]
            assert pic in LABS or pic in ("cuadrado", "aristas", "equilatero", "seis", "siete", "pivotes", "borrar", "esquinas", "alturas", "trayectorias")
        if body.startswith("@"):
            lab=body[1:]
            assert lab in LABS
        slides.append(NS(kind=kind,name=name,body=body,lab=lab,pic=pic))
    return slides
