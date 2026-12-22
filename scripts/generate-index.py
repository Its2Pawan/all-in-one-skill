import os,json,re,collections
base=os.path.expanduser("~/workspace/custom-skills")
cats=[
 ("webdev",["webdev","frontend","website","landing","nextjs","react","vue","html","css","tailwind"]),
 ("youtube-video",["youtube","yt-","video","reel","shorts","tiktok","clip","ffmpeg","remotion","hyperframe"]),
 ("game-dev",["game","godot","unity","unreal","voxel","physics","terrain","level-design","multiplayer","netcode"]),
 ("discord",["discord"]),
 ("minecraft",["minecraft","modrinth","paper","spigot","bukkit"]),
 ("automation",["automation","workflow","zapier","n8n","rube"]),
 ("voice-audio",["voice","audio","music","tts","speech","podcast","sound"]),
 ("design",["design","ui-ux","ux","figma","logo","brand","image","art","icon"]),
 ("android-mobile",["android","mobile","kotlin","flutter","react-native","ios","apk"]),
 ("security",["security","cyber","pentest","vuln","auth","crypto","1password"]),
 ("ai-agents",["agent","ai-","llm","ml-","machine-learning","prompt","claude","openai","mcp"]),
 ("backend",["python","node","backend","api","fastapi","django","express","golang","rust","java"]),
 ("database",["database","sql","mongo","postgres","mysql","redis","sqlite","supabase","firebase"]),
 ("devops-hosting",["devops","docker","kubernetes","hosting","server","vps","pterodactyl","cloud","deploy","linux","terminal","shell"]),
 ("marketing-social",["marketing","seo","social","instagram","facebook","twitter","ads","email-marketing","growth"]),
 ("writing-content",["writing","content","script","story","copy","blog","document","presentation","slide"]),
 ("business-finance",["finance","business","ecommerce","shopify","stripe","payment","sales","crm","accounting"]),
 ("testing-qa",["test","qa","debug","quality","lint","review","audit"]),
 ("git-github",["git","github","ci-cd","actions"]),
]
def cat(name):
 n=name.lower()
 for c,ks in cats:
  if any(k in n for k in ks): return c
 return "general"
skills=[]
for d in sorted(os.listdir(base)):
 p=os.path.join(base,d)
 if not os.path.isdir(p): continue
 desc=""
 sm=os.path.join(p,"SKILL.md")
 if os.path.exists(sm):
  try:
   t=open(sm,errors="ignore").read(3000)
   m=re.search(r'description:\s*>-?\s*\n((?:\s+.+\n)+)',t) or re.search(r'description:\s*(.+)',t)
   if m: desc=" ".join(m.group(1).split()).strip('"')[:220]
   else:
    lines=[l.strip('# ').strip() for l in t.splitlines() if l.strip() and not l.startswith('---')][:3]
    desc=" ".join(lines)[:220]
  except: pass
 skills.append({"name":d,"category":cat(d),"path":f"~/workspace/custom-skills/{d}/SKILL.md","description":desc})
counts=collections.Counter(s["category"] for s in skills)
out={"name":"all-in-one","author":"Its2Pawan","total_skills":len(skills),"categories":dict(sorted(counts.items())),"skills":skills}
dest=os.path.expanduser("~/workspace/your_files/all-in-one-skill/catalog/skills-index.json")
json.dump(out,open(dest,"w"),indent=1,ensure_ascii=False)
print(len(skills),dict(counts),os.path.getsize(dest))
