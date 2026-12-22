#!/usr/bin/env node
const fs=require('fs'),path=require('path'),os=require('os');
const root=path.join(__dirname,'..');
const skillsDir=path.join(root,'skills');
const targets={
  claude:['.claude','skills'], codex:['.codex','skills'], cursor:['.cursor','skills'],
  gemini:['.gemini','skills'], copilot:['.github','skills'], windsurf:['.windsurf','skills'],
  muse:['workspace','custom-skills'], agents:['.agents','skills']
};
function list(){return fs.readdirSync(skillsDir).filter(d=>fs.existsSync(path.join(skillsDir,d,'SKILL.md'))).sort();}
function copy(src,dst){fs.mkdirSync(dst,{recursive:true});for(const e of fs.readdirSync(src,{withFileTypes:true})){const s=path.join(src,e.name),t=path.join(dst,e.name);e.isDirectory()?copy(s,t):fs.copyFileSync(s,t);}}
const [cmd='help',arg,arg2]=process.argv.slice(2);
if(cmd==='list'){const all=list();console.log(all.join('\n'));console.log(`\n${all.length} skills`);}
else if(cmd==='search'){const q=(arg||'').toLowerCase();const hits=list().filter(s=>s.toLowerCase().includes(q));console.log(hits.join('\n')||'No matches');console.log(`${hits.length} matches`);}
else if(cmd==='install'){
  const agent=(arg||'agents').toLowerCase();
  if(agent==='all'){for(const a of Object.keys(targets)) install(a,arg2);}
  else install(agent,arg2);
  function install(a,only){
    const t=targets[a]; if(!t){console.error('Unknown agent '+a+'. Use: '+Object.keys(targets).join(', ')+', all');process.exit(1);}
    const base=process.argv.includes('--project')?process.cwd():os.homedir();
    const dest=path.join(base,...t);
    const names=only?only.split(','):list();
    let n=0; for(const name of names){const s=path.join(skillsDir,name); if(!fs.existsSync(s)){console.error('Skip missing '+name);continue;} copy(s,path.join(dest,name)); n++;}
    // also install router
    const router=path.join(dest,'all-in-one'); fs.mkdirSync(router,{recursive:true}); fs.copyFileSync(path.join(root,'SKILL.md'),path.join(router,'SKILL.md'));
    console.log(`Installed ${n} skills + all-in-one router -> ${dest}`);
  }
}
else{console.log(`all-in-one-skill Collected by Its2Pawan\n\nUsage:\n  npx -y github:Its2Pawan/all-in-one-skill list\n  npx -y github:Its2Pawan/all-in-one-skill search youtube\n  npx -y github:Its2Pawan/all-in-one-skill install claude\n  npx -y github:Its2Pawan/all-in-one-skill install codex\n  npx -y github:Its2Pawan/all-in-one-skill install cursor\n  npx -y github:Its2Pawan/all-in-one-skill install gemini\n  npx -y github:Its2Pawan/all-in-one-skill install copilot --project\n  npx -y github:Its2Pawan/all-in-one-skill install windsurf\n  npx -y github:Its2Pawan/all-in-one-skill install all\n  npx -y github:Its2Pawan/all-in-one-skill install claude webdev,yt-viral`);}
