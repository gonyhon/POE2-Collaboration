import fs from 'node:fs/promises';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
const repo=path.resolve(import.meta.dirname,'..');
const manifest=JSON.parse(await fs.readFile(path.join(repo,'corpus/MANIFEST.json'),'utf8'));
const arg=process.argv[2];const verify=arg==='--verify';
if(!arg){console.error('Usage: node scripts/restore-corpus.mjs --verify | <new-output-directory>');process.exit(2);}
const out=verify?null:path.resolve(arg);const hash=b=>createHash('sha256').update(b).digest('hex');
if(out){try{await fs.mkdir(out);}catch(e){if(e.code!=='EEXIST')throw e;if((await fs.readdir(out)).length)throw Error('Output directory must be empty.');}}
let count=0;
for(const e of manifest.entries){const stored=await fs.readFile(path.join(repo,'corpus',e.stored_path));if(hash(stored)!==e.stored_sha256)throw Error('Stored hash mismatch: '+e.stored_path);const raw=e.encoding==='gzip'?gunzipSync(stored):stored;if(raw.length!==e.bytes||hash(raw)!==e.sha256)throw Error('Original hash mismatch: '+e.path);
 if(out){const dest=path.resolve(out,e.root,e.path);if(!dest.startsWith(out+path.sep))throw Error('Unsafe path');await fs.mkdir(path.dirname(dest),{recursive:true});await fs.writeFile(dest,raw,{flag:'wx'});}
 if(++count%2000===0)console.log('Verified files:',count);
}
console.log(JSON.stringify({verified:count,excluded_runtime_files:manifest.excluded.length,output:out}));
