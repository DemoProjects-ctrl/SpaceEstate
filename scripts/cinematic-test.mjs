import {chromium} from 'playwright-core';
import assert from 'node:assert/strict';
import serverlessChromium from '@sparticuz/chromium';
const base=process.env.TEST_BASE_URL||'http://127.0.0.1:8092';
const proxy=process.env.TEST_USE_PROXY==='1'&&process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined;
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||await serverlessChromium.executablePath(),headless:true,proxy,args:[...serverlessChromium.args.filter(x=>!x.includes('disable-webgl')&&!x.includes('disable-software-rasterizer')),'--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader',...(proxy?['--ignore-certificate-errors']:[])]});
try {
 const page=await browser.newPage({viewport:{width:1440,height:900}});const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')console.log('console:',m.text().slice(0,150))});
 await page.goto(base,{waitUntil:'networkidle'});await page.getByRole('heading',{name:'A new dimension of real estate.'}).waitFor();await page.screenshot({path:'/tmp/cine-home.png',fullPage:false});assert.equal(await page.locator('.project-card').count(),6);
 await page.getByRole('button',{name:'Start cinematic tour'}).click();
 await page.getByRole('heading',{name:'Choose your plot.'}).waitFor({timeout:60000});
 assert.equal(await page.locator('.cinema canvas').count(),1);
 await page.screenshot({path:'/tmp/cine-overview.png'});
 let hit=false;
 for(const [x,y] of [[720,440],[680,400],[630,420],[775,450],[765,385],[699,465]]){await page.mouse.move(x,y);await page.waitForTimeout(150);if(await page.getByRole('tooltip').count()){hit=true;break;}}
 assert.ok(hit,'Pointer intersects a real terrain hotspot');await page.mouse.move(1200,170);console.log('PASS cinematic intro, real terrain overview and spatial hover');
 await page.getByRole('button',{name:'Browse 24 spaces'}).click();assert.equal(await page.locator('.cine-inventory-list button').count(),24);
 await page.locator('.cine-inventory-list button').filter({hasText:'Sold'}).first().click();await page.getByRole('status').filter({hasText:'sold'}).waitFor();assert.equal(await page.locator('.cine-pass').count(),0);
 await page.locator('.cine-inventory-list button').filter({hasText:'Available'}).first().click();
 await page.locator('.cine-pass').waitFor({timeout:45000});await page.screenshot({path:'/tmp/cine-pass.png'});console.log('PASS unavailable guard, continuous fly-in and property card');
 await page.getByRole('button',{name:'Shortlist project',exact:true}).click();await page.getByRole('button',{name:'Shortlisted',exact:true}).waitFor();
 await page.locator('.cine-pass').getByRole('button',{name:'Choose another space'}).click();await page.getByRole('heading',{name:'Choose your plot.'}).waitFor({timeout:45000});
 await page.getByRole('button',{name:'Aerial',exact:true}).click();await page.getByRole('heading',{name:'Choose your plot.'}).waitFor({timeout:45000});await page.screenshot({path:'/tmp/cine-aerial.png'});
 await page.locator('#cine-project').selectOption('se-harmony');await page.getByRole('heading',{name:'Choose your space.'}).waitFor({timeout:60000});
 await page.screenshot({path:'/tmp/cine-buildings.png'});
 await page.locator('.cine-caption .cine-gold').click();assert.equal(await page.locator('.cine-inventory-list button').count(),144);
 await page.locator('.cine-inventory-list button').filter({hasText:'Available'}).first().click();await page.locator('.cine-pass').waitFor({timeout:45000});
 await page.getByRole('button',{name:'Close cinematic tour'}).click();await page.getByRole('heading',{name:'A new dimension of real estate.'}).waitFor();console.log('PASS shortlist, return flight, aerial and multi-project unit selection');
 const mobile=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1});await mobile.goto(base+'/#cinematic/se-orchard',{waitUntil:'networkidle'});await mobile.getByRole('heading',{name:'Choose your plot.'}).waitFor({timeout:60000});await mobile.screenshot({path:'/tmp/cine-mobile.png'});
 assert.equal(await mobile.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth),false);await mobile.getByRole('button',{name:'Browse 24 spaces'}).click();await mobile.locator('.cine-inventory-list button').filter({hasText:'Available'}).first().click();await mobile.locator('.cine-pass').waitFor({timeout:45000});await mobile.screenshot({path:'/tmp/cine-mobile-pass.png'});console.log('PASS direct URL, responsive mobile flow and bottom-sheet property card');
 assert.deepEqual(errors,[]);
}finally{await browser.close()}
