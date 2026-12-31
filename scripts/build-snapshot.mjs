import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import {execFileSync} from 'node:child_process';

const context={window:{}};
vm.runInNewContext(fs.readFileSync('explorer/config.js','utf8'),context);
const config=context.window.EXPLORER_CONFIG;
const repository={...config.repository,url:'https://github.com/'+config.repository.owner+'/'+config.repository.name};
const api='https://api.github.com/repos/'+repository.owner+'/'+repository.name;
const token=process.env.GITHUB_TOKEN;
const excluded=p=>(config.excludePrefixes||[]).some(prefix=>p.startsWith(prefix))||(config.excludeFiles||[]).includes(p);
const supported=p=>/\.(md|markdown|txt|csv|tsv|json|ya?ml|xml|html?|css|js|mjs|ts|py|svg|ini|toml|rst)$/i.test(p)||/(^|\/)(license|notice|makefile)$/i.test(p);
const files=execFileSync('git',['ls-files','-z'],{encoding:'utf8'}).split('\0').filter(Boolean).filter(p=>!excluded(p)).flatMap(p=>{
  const stat=fs.lstatSync(p);
  if(!stat.isFile())return [];
  return [{path:p,size:stat.size,text:supported(p)&&stat.size<=200000?fs.readFileSync(p,'utf8'):''}];
});
const tasks=[];
for(let page=1;;page++){
  const response=await fetch(api+'/issues?state=all&per_page=100&page='+page,{headers:{Accept:'application/vnd.github+json',...(token?{Authorization:'Bearer '+token}:{}),'X-GitHub-Api-Version':'2022-11-28'}});
  if(!response.ok)throw new Error('GitHub issues request returned '+response.status);
  const list=await response.json();
  tasks.push(...list.filter(i=>!i.pull_request).map(i=>({number:i.number,title:i.title,body:i.body||'',state:i.state,url:i.html_url,createdAt:i.created_at,updatedAt:i.updated_at,labels:i.labels.map(l=>typeof l==='string'?l:l.name),milestone:i.milestone?.title||null})));
  if(list.length<100)break;
}
const snapshot={repository,capturedAt:new Date().toISOString(),files,tasks};
const target=process.argv[2]||'_site/snapshot.js';
fs.mkdirSync(path.dirname(target),{recursive:true});
fs.writeFileSync(target,'window.REPOSITORY_SNAPSHOT = '+JSON.stringify(snapshot)+';\n');
console.log('Snapshot: '+tasks.length+' issues, '+files.length+' files');
