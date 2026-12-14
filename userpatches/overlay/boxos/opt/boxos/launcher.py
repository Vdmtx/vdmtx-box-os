#!/usr/bin/env python3
import os, pathlib, subprocess, tkinter as tk
from tkinter import filedialog, messagebox

BG='#10151d'; TILE='#202934'; FG='#f0f4fa'; MUTED='#9eaec2'
root=tk.Tk(); root.title('VDMTX BOX OS'); root.configure(bg=BG); root.attributes('-fullscreen',True)
root.option_add('*Font',('DejaVu Sans',13))
buttons=[]; children=[]

def launch(*cmd):
    try:
        children[:]=[p for p in children if p.poll() is None]
        children.append(subprocess.Popen(cmd,start_new_session=True))
    except OSError as e: messagebox.showerror('Box OS',str(e))

def films():
    home=pathlib.Path('/media')/os.environ.get('USER','')
    p=filedialog.askopenfilename(title='Escolha um filme ou anime',initialdir=str(home if home.is_dir() else '/media'),filetypes=[('Videos','*.mkv *.mp4 *.avi *.webm *.mov *.m4v *.ts'),('Todos','*')])
    if p: launch('/usr/local/bin/boxos-player',p)

def terminal(*args): launch('xterm','-fa','DejaVu Sans Mono','-fs','13','-e',*args)
def status(): terminal('bash','-c','ip -br addr; echo; systemctl is-active nginx ssh smbd; echo; free -h; echo; lsblk -o NAME,SIZE,TYPE,TRAN,MOUNTPOINTS; echo; read -r -p "Enter para fechar" x')
def network(): terminal('nmtui')
def drive(): launch('firefox-esr','https://drive.google.com/')
def arcade(): launch('retroarch','--menu')
def power():
    if messagebox.askyesno('Desligar','Desligar o Box OS e seus servidores?'): launch('systemctl','poweroff')

top=tk.Frame(root,bg=BG); top.pack(fill='x',padx=34,pady=(25,18))
tk.Label(top,text='VDMTX BOX OS',font=('DejaVu Sans',28,'bold'),bg=BG,fg=FG).pack(side='left')
tk.Button(top,text='Desligar',command=power,bg=TILE,fg=FG,activebackground='#344b62',activeforeground=FG,bd=0,padx=16,pady=10).pack(side='right')
tk.Label(root,text='HOME EDITION   /   RK3229   /   ALPHA 0.1',bg=BG,fg=MUTED,anchor='w').pack(fill='x',padx=36)
body=tk.Frame(root,bg=BG); body.pack(fill='both',expand=True,padx=30,pady=18)
items=[('Internet','Navegador','#75a7f4',lambda:launch('firefox-esr')),('Filmes e animes','MPV · legendas','#e4ad68',films),('Arquivos','USB e pastas','#efd37b',lambda:launch('pcmanfm','/media')),('Arcade','RetroArch','#b59bea',arcade),('Servidor','Rede e serviços','#79caa9',status),('Google Drive','Acesso web','#87b6dc',drive),('Downloads','Pasta local','#76bfcf',lambda:launch('pcmanfm',str(pathlib.Path.home()/'Downloads'))),('Monitoramento','CPU · RAM · discos','#d79d9d',status),('Configurações','Wi-Fi e rede','#b3bac5',network)]
(pathlib.Path.home()/'Downloads').mkdir(exist_ok=True)
for i,(label,desc,color,cmd) in enumerate(items):
    b=tk.Button(body,text=label+'\n'+desc,font=('DejaVu Sans',16,'bold'),bg=TILE,fg=color,activebackground='#344b62',activeforeground=FG,bd=0,highlightthickness=3,highlightcolor='#92b6ff',highlightbackground=TILE,command=cmd,takefocus=True,wraplength=250)
    b.grid(row=i//3,column=i%3,sticky='nsew',padx=6,pady=6); buttons.append(b)
for n in range(3): body.grid_rowconfigure(n,weight=1); body.grid_columnconfigure(n,weight=1,uniform='tile')
def move(delta):
    try: i=buttons.index(root.focus_get())
    except ValueError: i=0
    buttons[(i+delta)%len(buttons)].focus_set(); return 'break'
for key,delta in [('<Left>',-1),('<Right>',1),('<Up>',-3),('<Down>',3)]: root.bind(key,lambda e,d=delta:move(d))
root.bind('<Return>',lambda e: root.focus_get().invoke() if isinstance(root.focus_get(),tk.Button) else None)
root.bind('<Escape>',lambda e: root.attributes('-fullscreen',not root.attributes('-fullscreen')))
tk.Label(root,text='Biblioteca local  •  Servidores em segundo plano  •  Fase experimental',fg=MUTED,bg=BG,anchor='w').pack(fill='x',padx=36,pady=(0,20))
buttons[0].focus_set(); root.mainloop()
