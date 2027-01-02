const fs=require('fs')
module.exports=new Function(['validator','metrics','biome','climate','engine','atlas'].map(p=>fs.readFileSync(__dirname+'/'+p+'.js','utf8')).join('\n')+'\nreturn {defaults,generate,check,audit,metrics,thermalTests,names,compare,atlas,origin,compressedAtlas}')()
