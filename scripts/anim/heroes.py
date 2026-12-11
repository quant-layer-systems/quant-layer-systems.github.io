"""Page-header and project animations (and reduced-motion stills).
Usage: python3 scripts/anim/heroes.py . [rings neural pipeline surface estate chain carousel opencentral]"""

import importlib, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
out = pathlib.Path(sys.argv[1]) / "media/derived/anim"
out.mkdir(parents=True, exist_ok=True)
SCENES = {"rings": "hero-home", "neural": "hero-ai-ml", "pipeline": "hero-software",
          "surface": "hero-trading", "estate": "hero-enterprise", "chain": "hero-blockchain",
          "carousel": "hero-projects",
          "opencentral": "project-opencentral"}
NO_STILL = {"opencentral"}
only = sys.argv[2:] or list(SCENES)
for mod in only:
    m = importlib.import_module(mod)
    for animate, suffix in ((True, ""), (False, "-still"))[:1 if mod in NO_STILL else 2]:
        p = out / f"{SCENES[mod]}{suffix}.svg"
        p.write_text(m.build(animate))
        print(p.name, p.stat().st_size)
