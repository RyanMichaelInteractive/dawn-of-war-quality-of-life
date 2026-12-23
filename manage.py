"""Offline, additive installer for the exact tested Steam build. Python 3.9+."""
import argparse,hashlib,json,os,sys,zlib
from pathlib import Path
sys.dont_write_bytecode=True
import stock
BASE=Path(__file__).resolve().parent
def digest(data):return hashlib.sha256(data).hexdigest()
def require(test,reason):
    if not test:raise ValueError(str(reason))
def safe(root,name):
    require('\\' not in name and ':' not in name and all(p not in ('','.','..') for p in name.split('/')),name)
    p=root/name
    require(p.resolve()==p and not p.is_symlink(),f'Link or redirected path: {p}')
    return p
def readjson(name):return json.loads((BASE/name).read_bytes())
def generate(root,manifest,recipes):
    files={}
    for name,expected in manifest['files'].items():
        d=safe(BASE/'files',name).read_bytes()
        require(digest(d)==expected,name)
        files[name]=d
    archives={}
    for name,step in recipes.items():
        archive=safe(root,step['archive'])
        if archive not in archives:archives[archive]=dict(stock.index(archive))
        d=stock.read(archives[archive][step['entry']])
        require(digest(d)==step['stock'],f'Incompatible local asset for {name}')
        if step['patch']:
            b=safe(BASE/'patches',step['patch']).read_bytes()
            require(digest(b)+'.delta'==step['patch'],'Damaged patch')
            if b[:1]==b'X':
                mask=zlib.decompress(b[1:])
                require(len(mask)==len(d),name)
                d=bytes(x^y for x,y in zip(d,mask))
            elif b[:1]==b'D':
                c=zlib.decompressobj(zdict=d[-32768:])
                d=c.decompress(b[1:])+c.flush()
                require(c.eof,name)
            else:raise ValueError('Unknown patch')
        if step.get("taskbar"):
            from hud import bind_button
            d=bind_button(d, step.get('legacy'))
        if step.get("hud"):
            from hud import install_button
            d=install_button(d, step.get('legacy'))
        require(digest(d)==step['target'],name)
        files[name]=d
    return files
def run(action,root):
    root=root.resolve(strict=True)
    m=readjson('manifest.json')
    recipes=readjson('recipe.json')
    hashes={**m['files'],**{n:r['target'] for n,r in recipes.items()}}
    require(len(set(n.lower() for n in hashes))==len(hashes),'Path conflict')
    paths={n:safe(root,n) for n in hashes}
    receipt=safe(root,'.rmi-'+m['package']+'.json')
    identity=dict(package=m['package'],version=m['version'],files=hashes)
    # DXP3 takes priority over its DXP2 parent, including a legacy RC2 override.
    if action!='uninstall':
        for n in paths:
            if n.startswith('DXP2/') and not n.endswith(('.screen','taskbar.lua')):
                shadow=safe(root,'DXP3/'+n[5:])
                require(not shadow.exists(),f'Conflicting Soulstorm override: {shadow}')
    if action in ('verify','uninstall'):
        require(receipt.is_file() and json.loads(receipt.read_bytes())==identity,'No matching installation receipt')
        for n,p in paths.items():
            require(p.is_file() and digest(p.read_bytes())==hashes[n],f'Changed or missing: {n}. No removal attempted.')
        if action=='uninstall':
            for p in paths.values():p.unlink()
            receipt.unlink()
    else:
        require(digest(safe(root,'W40k.exe').read_bytes())==m['exe'],'Requires Steam build 27110885')
        for p in [receipt,*paths.values()]:require(not p.exists(),f'Conflict: {p}')
        files=generate(root,m,recipes)
        if action=='install':
            created=[]
            try:
                for p,d in [*((paths[n],d) for n,d in files.items()),(receipt,json.dumps(identity,indent=2).encode())]:
                    p.parent.mkdir(exist_ok=True,parents=True)
                    with p.open('xb') as f:
                        created.append(p)
                        f.write(d)
                    require(p.read_bytes()==d,p)
            except BaseException:
                for p in reversed(created):p.unlink(missing_ok=True)
                raise
    print(m['package'],m['version'],action,len(paths),'files OK')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['check','install','verify','uninstall'])
    parser.add_argument('game',type=Path,help='Directory containing W40k.exe')
    args=parser.parse_args()
    try:run(args.action,args.game)
    except (OSError,ValueError,KeyError,zlib.error) as e:sys.exit('Stopped: '+str(e))
