"""Interactive front end. All file operations go through the package manager."""
from pathlib import Path
import os,sys
sys.dont_write_bytecode=True
import manage

def initial_folder():
    paths=[]
    if os.name=='nt':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\Valve\Steam') as key:
                paths.append(Path(winreg.QueryValueEx(key,'SteamPath')[0]))
        except OSError:pass
    if os.environ.get('ProgramFiles(x86)'):
        paths.append(Path(os.environ['ProgramFiles(x86)'])/'Steam')
    for steam in paths:
        game=steam/'steamapps/common/Dawn of War Definitive Edition'
        if (game/'W40k.exe').is_file():return game
    return Path.home()

def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    meta=manage.readjson('manifest.json')
    title={'qol':'Quality of Life Collection','necron':'Necron Colours'}[meta['package']]
    root=tk.Tk()
    root.title('Ryan Michael Interactive')
    area=ttk.Frame(root,padding=22)
    area.pack(expand=True,fill='both')
    area.columnconfigure(0,weight=1)
    def label(line,**kw):
        ttk.Label(area,text=line,**kw).grid(column=0,columnspan=2,sticky='w',pady=(0,10))
    label(title+'   '+meta['version'],font=('Segoe UI',15,'bold'))
    label('Close the game first. Select the Steam game folder containing W40k.exe.')
    initial=initial_folder()
    folder=tk.StringVar(value=str(initial) if (initial/'W40k.exe').is_file() else '')
    def browse():
        chosen=filedialog.askdirectory(parent=root,initialdir=str(initial),mustexist=True)
        if chosen:folder.set(chosen)
    ttk.Entry(area,textvariable=folder,width=64).grid(row=2,column=0,sticky='ew',padx=(0,8))
    ttk.Button(area,text='Browse…',command=browse).grid(row=2,column=1)
    buttons=ttk.Frame(area)
    buttons.grid(row=3,column=0,columnspan=2,pady=15,sticky='w')
    def action(kind):
        if not folder.get().strip():
            browse()
            if not folder.get().strip():return
        path=Path(folder.get().strip().strip('"'))
        try:
            if kind in ('install','uninstall'):
                if not messagebox.askokcancel(title,kind.capitalize()+' '+title+'?\n\n'+str(path),parent=root):return
            manage.run(kind,path)
            if kind=='install':manage.run('verify',path)
        except Exception as exc:
            messagebox.showerror('Setup stopped',str(exc)+'\n\nKeep your files and check README.md before retrying.',parent=root)
            return
        result={'check':'Ready to install. No files changed.',
            'install':'Installed and verified. Set Steam launch options to -dev.',
            'verify':'All installed files match this release.',
            'uninstall':'Removed. Restore launch options if no other mod needs -dev.'}
        messagebox.showinfo(title,result[kind],parent=root)
    for kind in ('check','install','verify','uninstall'):
        ttk.Button(buttons,text=kind.capitalize(),command=lambda k=kind:action(k)).pack(side='left',padx=(0,8))
    label('Check tests a clean folder. Verify checks an installed copy. Keep this folder for removal.')
    root.mainloop()

if __name__=='__main__':main()
