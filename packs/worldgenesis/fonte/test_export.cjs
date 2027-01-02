const {defaults,generate,atlas,compressedAtlas}=require('./core.cjs')
const assert=require('node:assert/strict'),zlib=require('node:zlib'),fs=require('node:fs')
;(async()=>{
 const a=generate({...defaults,seed:11},384)
 const blob=await compressedAtlas(a)
 assert.deepEqual(zlib.gunzipSync(Buffer.from(await blob.arrayBuffer())),Buffer.from(atlas(a)))
 assert.deepEqual(zlib.gunzipSync(fs.readFileSync('../config/worldgenesis/active.wga.gz')),Buffer.from(atlas(a)))
 console.log('PASS: arquivo exportado pelo helper do preview e atlas do pack são idênticos descompactados')
})().catch(e=>{console.error(e);process.exitCode=1})
