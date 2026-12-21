import json,subprocess,sys,os
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
out={}
for n in sys.argv[1:]:
    d=f"l{n}"; sc=json.load(open(f"{d}/course.json"))["scenes"]; t=0; ch=[]
    for s in sc:
        p=f"{d}/out2/{s['id']}.mp4"
        if not os.path.exists(p): ch=None; break
        if s["type"]=="section" or (not ch and s["type"]=="title"):
            title=s["title"] if s["type"]=="section" else "Introduction"
            if s["type"]=="title" or not ch: title="Introduction" if not ch else title
            ch.append((t,title))
        t+=dur(p)
    if ch:
        if ch[0][0]>0: ch[0]=(0,ch[0][1])
        def fmt(x): x=int(x); return f"{x//60}:{x%60:02d}" if x<3600 else f"{x//3600}:{x%3600//60:02d}:{x%60:02d}"
        out[n]=[f"{fmt(a)} {b}" for a,b in ch]
json.dump(out,open("/home/claude/video/chapters.json","w"),indent=1)
for k,v in out.items(): print(k,len(v),v[:3])
