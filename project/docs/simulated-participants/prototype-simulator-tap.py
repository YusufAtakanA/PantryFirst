"""Prototype simulator for AI test participants. Mirrors the Figma prototype links.
usage: python tap.py SESSION start SCREEN | tap "visible text" | back | where"""
import sys, json, os, datetime
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
TABS = [("my food", "99"), ("me", "99")]
M = {  # screen -> [(label substring, destination)]; BACK = go to previous screen
 "01_home":   [("find a meal","02_meals"),("see all my food","99"),("30 min","01c_time_equipment"),("microwave + pan","01c_time_equipment"),("add food","04_addfood")],
 "01b_empty": [("scan my groceries","04_addfood"),("tap common fresh","99"),("add food","04_addfood")],
 "02_meals":  [("<","BACK"),("spinach & yogurt pasta","03_recipe"),("chicken & spinach wrap","99"),("rice bowl","99"),("tonight","01_home"),("add food","04_addfood")],
 "02b_noresult":[("<","BACK"),("allow 30","02_meals"),("allow the pan","02_meals"),("tonight","01_home"),("add food","04_addfood")],
 "03_recipe": [("<","BACK"),("start cooking","03c_cooking"),("tonight","01_home"),("add food","04_addfood")],
 "03b_error": [("<","BACK"),("cook without","05_done"),("choose another","02_meals"),("tonight","01_home"),("add food","04_addfood")],
 "05_done":   [("save leftovers","01a_after"),("no leftovers","01a_after"),("tonight","01_home"),("add food","04_addfood")],
 "04_addfood":[("add to my food","01_home"),("edit date","99"),("not this product","99"),("tonight","01_home")],
 "99":        [("go back","BACK")],
 "01c_time_equipment": [("<","BACK"),("show meals","02_meals"),("tonight","01_home"),("add food","04_addfood")],
 "03c_cooking": [("<","BACK"),("next step","99"),("finished","05_done"),("tonight","01_home"),("add food","04_addfood")],
 "01a_after": [("undo","01_home"),("find a meal","02_meals"),("30 min","01c_time_equipment"),("microwave + pan","01c_time_equipment"),("see all my food","99"),("add food","04_addfood")],
}
def img(s): return os.path.join(ROOT,"screens",s+".png")
sess, cmd = sys.argv[1], sys.argv[2]; arg = sys.argv[3] if len(sys.argv)>3 else ""
sf = os.path.join(ROOT,"logs",sess+".state.json"); lf = os.path.join(ROOT,"logs",sess+".jsonl")
st = json.load(open(sf)) if os.path.exists(sf) else {"stack":[]}
def log(**k):
    k["t"]=datetime.datetime.now().strftime("%H:%M:%S"); open(lf,"a",encoding="utf-8").write(json.dumps(k,ensure_ascii=False)+"\n")
if cmd=="start":
    st["stack"]=[arg]; out="Now showing: "+img(arg); log(cmd="start",screen=arg)
elif cmd=="where":
    out="Now showing: "+img(st["stack"][-1])
else:
    cur = st["stack"][-1]; dest=None
    if cmd=="back": dest="BACK" if len(st["stack"])>1 else None
    else:
        a=arg.lower().strip()
        if a.startswith("<") or a=="back":
            if any(l=="<" for l,_ in M[cur]): dest="BACK"
        else:
          for lab,d in M[cur]+([] if cur=="99" else TABS):
            if (lab==a) if lab in ("me","<") else (lab in a): dest=d; break
    if dest is None: out="Nothing happens. (The screen stays the same.)"
    elif dest=="BACK": st["stack"].pop(); out="Now showing: "+img(st["stack"][-1])
    elif dest==cur: out="Nothing happens. (You are already here.)"
    else: st["stack"].append(dest); out="Now showing: "+img(dest)
    log(cmd=cmd,label=arg,frm=cur,to=st["stack"][-1],result=out.split(":")[0])
json.dump(st,open(sf,"w")); print(out)
