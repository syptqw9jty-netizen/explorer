const validator=require('gltf-validator'),fs=require('fs'),path=require('path');
(async()=>{let root=path.dirname(__dirname),results={};for(let file of fs.readdirSync(root).filter(q=>q.endsWith('.glb'))){
 let p=await validator.validateBytes(new Uint8Array(fs.readFileSync(path.join(root,file))),{uri:file,maxIssues:32});
 results[file]={validator:p.validatorVersion,fehler:p.issues.numErrors,warnungen:p.issues.numWarnings,hinweise:p.issues.numInfos,statistik:p.info,meldungen:p.issues.messages.slice(0,8)};
 if(p.issues.numErrors+p.issues.numWarnings)console.log(file,p.issues.numErrors,p.issues.numWarnings,p.issues.messages[0])
}
console.log('Anzahl',Object.keys(results).length);fs.writeFileSync(path.join(root,'gltf_validator.json'),JSON.stringify(results,null,2))})()
