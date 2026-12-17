"""CLI: demo | route <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"""
import json, sys
from . import __version__
from .core import RouteError, chart_svg, demo, route
from .server import serve
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    clean=[]; skip=False
    for x in args:
        if skip: skip=False; continue
        if x=="--lang": skip=True; continue
        clean.append(x)
    cmd=clean[0] if clean else "help"
    try:
        if cmd in ("--version","version"): print(f"ara1326 {__version__}")
        elif cmd=="demo": print(json.dumps(demo(),ensure_ascii=False,indent=2))
        elif cmd=="route":
            if len(clean)<2: raise RouteError("usage: route <file.json>")
            with open(clean[1],encoding="utf-8") as fh: data=json.load(fh)
            print(json.dumps(route(data),ensure_ascii=False,indent=2))
        elif cmd=="grafico":
            svg=chart_svg()
            if len(clean)>1:
                with open(clean[1],"w",encoding="utf-8") as fh: fh.write(svg)
            else: sys.stdout.write(svg)
        elif cmd=="serve": serve()
        else:
            print("ARA 1326 · Traditional Music Guide "+__version__+"\nUsage: demo | route exemplo/stops.json | grafico [out.svg] | serve | --version")
            return 0 if cmd in ("help","--help","-h") else 2
    except (RouteError,ValueError,OSError) as exc:
        print(f"error: {exc}",file=sys.stderr); return 1
    return 0
