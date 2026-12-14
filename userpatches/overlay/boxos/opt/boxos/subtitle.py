#!/usr/bin/env python3
"""Busca em cache local; nunca grava no pendrive de midia."""
import hashlib, os, pathlib, subprocess, sys

def main():
    video = pathlib.Path(sys.argv[1]).resolve(strict=True)
    if not video.is_file(): return 1
    st=video.stat()
    key=hashlib.sha256(f'{video.name}:{st.st_size}:{st.st_mtime_ns}'.encode()).hexdigest()[:24]
    cache=pathlib.Path(os.environ.get('XDG_CACHE_HOME', pathlib.Path.home()/'.cache'))/'boxos'/'subs'/key
    cache.mkdir(parents=True, exist_ok=True)
    def pick(lang):
        aliases={'pt-BR':('pt-br','pob','por-br'),'pt':('pt','por'),'en':('en','eng')}
        for file in sorted(cache.glob('*.srt')):
            if file.stat().st_size and any(file.name.lower().endswith('.'+x+'.srt') for x in aliases[lang]): return file
    for lang in ('pt-BR','pt','en'):
        hit=pick(lang)
        if not hit:
            try:
                subprocess.run(['subliminal','download','-l',lang,'-d',str(cache),'--',str(video)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=45,check=False)
            except (OSError,subprocess.TimeoutExpired): pass
            hit=pick(lang)
        if hit:
            print(hit); return 0
    return 1
if __name__=='__main__': sys.exit(main())
