const fs=require('fs'),path=require('path');const{chromium}=require('playwright');
(async()=>{const browser=await chromium.launch({headless:true,channel:'chrome'});try{
 const page=await browser.newPage({viewport:{width:1600,height:1100},deviceScaleFactor:1});const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8784/output/comparison.html');await page.locator('#new').waitFor();
 if(await page.locator('iframe').count()!==1||await page.locator('#old').count())throw Error('Prior model is still displayed');
 for(const id of ['new']){const f=page.frameLocator('#'+id);await f.locator('canvas').waitFor();}
 await page.locator('#cover').uncheck();await page.locator('#iso').click();
 await page.waitForTimeout(800);await page.screenshot({path:'/tmp/transom-current-chassis.png',fullPage:true});
 const scenarios=[[-68,-.2],[18,0],[48,1.1]];
 for(const[crank,release]of scenarios){await page.locator('#crank').evaluate((e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));},crank);await page.locator('#release').evaluate((e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));},release);await page.locator('#site').check();await page.waitForTimeout(150);}
 await page.locator('#cover').check();await page.locator('#end').click();await page.waitForTimeout(300);
 if(errors.length)throw Error(errors.join('\n'));
 await page.locator('#iso').click();await page.locator('#site').uncheck();
 await page.locator('#crank').evaluate(e=>{e.value=18;e.dispatchEvent(new Event('input',{bubbles:true}));});await page.locator('#release').evaluate(e=>{e.value=0;e.dispatchEvent(new Event('input',{bubbles:true}));});
 await page.waitForTimeout(300);await page.screenshot({path:'/tmp/transom-current-covered.png',fullPage:true});
 fs.writeFileSync(path.join(__dirname,'output/browser_checks.json'),JSON.stringify({pass_all:true,frames:1,prior_model_displayed:false,page_errors:errors,checked_views:['perspective','end'],checked_controls:['covers','structure','crank','release'],motion_scenarios:scenarios,preview_files_local:['/tmp/transom-current-chassis.png','/tmp/transom-current-covered.png'],scope:'Local browser UI and rendered CAD meshes,not physical clearance proof.'},null,2)+'\n');console.log('PASS: one current-model frame,cover/site/motion controls,no JavaScript errors.');
}finally{await browser.close();}})().catch(e=>{console.error(e);process.exit(1);});
