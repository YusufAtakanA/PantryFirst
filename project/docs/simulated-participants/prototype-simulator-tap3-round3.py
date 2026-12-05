"""Round-3 prototype simulator (HW9 next step). Mirrors the refined Figma prototype links.
usage: python tap2.py SESSION start SCREEN | tap "visible text" | back"""
import sys, json, os, datetime
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
TABS = [("tonight", "01_home"), ("add food", "04_addfood"), ("my food", "99"), ("me", "99")]
CHIPS = [("30 min", "01c_time_equipment"), ("microwave + pan", "01c_time_equipment"), ("change", "01c_time_equipment")]
M = {
 "01_home": [("find a meal","02_meals"),("see all my food","99")] + CHIPS,
 "01c_time_equipment": [("<","BACK"),("microwave","01c2_microwave_off"),("show meals","02_meals")],
 "01c2_microwave_off": [("<","BACK"),("microwave","01c_time_equipment"),("show meals","02c_meals_no_microwave")],
 "02_meals": [("<","BACK"),("rice bowl","99"),("spinach & yogurt pasta","03_recipe"),("chicken & spinach wrap","99")],
 "02c_meals_no_microwave": [("<","BACK"),("spinach & yogurt pasta","03r_recipe"),("chicken & spinach wrap","99")],
 "03r_recipe": [("<","BACK"),("start cooking","03cr_cooking")],
 "03cr_cooking": [("<","BACK"),("next step","03dr_cooking_last"),("finished","05r_done")],
 "03dr_cooking_last": [("<","BACK"),("finish cooking","05r_done")],
 "05r_done": [("save leftovers","01ar_after_remembered"),("no leftovers","01ar_after_remembered")],
 "01ar_after_remembered": [("undo","01_home"),("find a meal","02c_meals_no_microwave"),("see all my food","99"),("30 min","01c2_microwave_off"),("hob + one pan","01c2_microwave_off"),("change","01c2_microwave_off")],
 "03_recipe": [("<","BACK"),("start cooking","03c_cooking")],
 "03b_error": [("<","BACK"),("cook without","05b_done_without"),("choose another","02_meals")],
 "03c_cooking": [("<","BACK"),("next step","03d_cooking_last"),("finished","05_done")],
 "03d_cooking_last": [("<","BACK"),("finish cooking","05_done")],
 "05_done": [("save leftovers","01a_after"),("no leftovers","01a_after")],
 "05b_done_without": [("save leftovers","01a2_after_without"),("no leftovers","01a2_after_without")],
 "01a_after": [("undo","01_home"),("find a meal","02_meals"),("see all my food","99")] + CHIPS,
 "01a2_after_without": [("undo","01_home"),("find a meal","02_meals"),("see all my food","99")] + CHIPS,
 "01d_added": [("undo","01_home"),("find a meal","02_meals"),("see all my food","99")] + CHIPS,
 "04_addfood": [("add to my food","01d_added"),("edit date","99"),("not this product","99")],
 "99": [("go back","BACK")],
}
def img(s): return os.path.join(ROOT, "screens3", s + ".png")
sess, cmd = sys.argv[1], sys.argv[2]; arg = sys.argv[3] if len(sys.argv) > 3 else ""
sf = os.path.join(ROOT, "logs3", sess + ".state.json"); lf = os.path.join(ROOT, "logs3", sess + ".jsonl")
os.makedirs(os.path.dirname(sf), exist_ok=True)
st = json.load(open(sf)) if os.path.exists(sf) else {"stack": []}
def log(**k):
    k["t"] = datetime.datetime.now().strftime("%H:%M:%S"); open(lf, "a", encoding="utf-8").write(json.dumps(k, ensure_ascii=False) + "\n")
if cmd == "start":
    st["stack"] = [arg]; out = "Now showing: " + img(arg); log(cmd="start", screen=arg)
else:
    cur = st["stack"][-1]; dest = None; a = arg.lower().strip().lstrip("✓ ").strip()
    if cmd == "back" or a.startswith("<"):
        if len(st["stack"]) > 1 and (cmd == "back" or any(l == "<" for l, _ in M[cur])): dest = "BACK"
    else:
        for lab, d in M[cur] + ([] if cur == "99" else TABS):
            if (lab == a) if lab in ("me",) else (lab in a): dest = d; break
    if dest is None: out = "Nothing happens. (The screen stays the same.)"
    elif dest == "BACK": st["stack"].pop(); out = "Now showing: " + img(st["stack"][-1])
    elif dest == cur: out = "Nothing happens. (You are already here.)"
    else: st["stack"].append(dest); out = "Now showing: " + img(dest)
    log(cmd=cmd, label=arg, frm=cur, to=st["stack"][-1], result=out.split(":")[0])
json.dump(st, open(sf, "w")); print(out)
