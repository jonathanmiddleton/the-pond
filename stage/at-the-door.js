// From the same measurements, do it one wave at a time.
// node at-the-door.js             prints the energy account
// node at-the-door.js 0 > call.wav    writes just the echo, turned up
// 0 first pair, 1 wood, 2 water, 3 second pair
'use strict';
const fs=require('node:fs'), path=require('node:path');
const input=fs.readFileSync(path.join(__dirname,'round-the-back.html'),'utf8');
const match=input.match(/<script id="measurements"[^>]*>data:application\/octet-stream;base64,([A-Za-z0-9+/=]+)<\/script>/);
if(!match) throw Error("No measurements");
const data=Buffer.from(match[1],'base64');
const n=36000, ticks=49600, samples=4960;
if(data.length!==8*(n+1+4*samples))throw Error("Incomplete");
const visitor=Number(process.argv[2]??0);
if(!Number.isInteger(visitor)||visitor<0||visitor>3)throw Error("Pick 0, 1, 2 or 3");
const r=new Float64Array(n),s=new Float64Array(n);
for(let i=0;i<n;i++){
  const a=data.readDoubleLE(i*8), b=data.readDoubleLE(i*8+8);
  if(!(a>0 && b>0))throw Error("Closed passage");
  r[i]=(a-b)/(a+b);
  s[i]=2*Math.sqrt(a*b)/(a+b);
}

// At step i the physical time is k+i/2 ticks. The far end admits no sound.
// Each return to a previous step waits one tick by this local clock.
const wave=new Float64Array(n+1), echo=new Float64Array(ticks);
let from=0,front=0,back=0,inside=0;
for(let k=0;k<ticks;k++){
  let x=k<samples?data.readDoubleLE(8*(n+1+samples*visitor+k)):0;
  from+=x*x;
  for(let i=0;i<n;i++){
    const y=wave[i+1];
    wave[i]=r[i]*x+s[i]*y;
    x=s[i]*x-r[i]*y;
  }
  echo[k]=wave[0];
  front+=wave[0]*wave[0];
  back+=x*x;
}
for(let i=1;i<n;i++) inside+=wave[i]*wave[i];
const error=from-front-back-inside;
if(!(Math.abs(error)<1e-10)) throw Error("Missing sound");
if(process.argv.length===2){
  console.log({from,front,back,inside,error});
}else{
  // 8 kHz mono PCM. All four examples have the same playback gain of 256.
  const out=Buffer.alloc(44+2*ticks);
  out.write('RIFF');out.writeUInt32LE(out.length-8,4);
  out.write('WAVEfmt ',8);out.writeUInt32LE(16,16);
  out.writeUInt16LE(1,20);out.writeUInt16LE(1,22);
  out.writeUInt32LE(8000,24);out.writeUInt32LE(16000,28);
  out.writeUInt16LE(2,32);out.writeUInt16LE(16,34);
  out.write('data',36);out.writeUInt32LE(2*ticks,40);
  for(let k=0;k<ticks;k++)out.writeInt16LE(Math.round(32767*256*echo[k]),44+2*k);
  process.stdout.write(out);
}
