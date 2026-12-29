// Draws ../icon-*.png from the logo in index.html. Needs Playwright.
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const svg=fs.readFileSync(__dirname+'/index.html','utf8').match(/const mark=\(\)=>`(.*?)`;/)[1],b=await chromium.launch();
for(const [n,z,k] of [['icon-180',180,68],['icon-192',192,68],['icon-512',512,68],['icon-maskable-512',512,54]]){const p=await b.newPage({viewport:{width:z,height:z}});
let bg='';for(let y=0;y<8;y++)for(let x=0;x<8;x++)bg+=svg.replace('<svg',`<svg style="position:absolute;height:5.5vh;left:${x*14-2+(y%2)*7}vw;top:${y*14-1}vh;opacity:.13;transform:rotate(12deg)"`);
await p.setContent(`<body style="margin:0;height:100vh;overflow:hidden;display:grid;place-items:center;color:#fff;background:#b01cf4">${bg}${svg.replace('<svg',`<svg style="height:${k}vh;position:relative"`)}`);await p.screenshot({path:`${__dirname}/../${n}.png`});await p.close()}
await b.close()})()
