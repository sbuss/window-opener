// Run after build_review.py and verify_manual.py; requires Playwright.
const fs=require('fs');
const path=require('path');
const {pathToFileURL}=require('url');
const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'chrome'});
 try{
  const page=await browser.newPage({viewport:{width:1440,height:1150},deviceScaleFactor:1});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(__dirname,'review.html')).href);
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,'verification.json'))).selector_limit_states;
  let n=0;
  for(const row of expected){
   await page.locator('#lo').setChecked(row.open_limit_actuated);
   await page.locator('#lc').setChecked(row.close_limit_actuated);
   await page.locator(`[data-command="${row.command}"]`).click();
   const text=await page.locator('#result').innerText();
   const prefix={STOP:'STOPPED',OPEN:'OPENING',CLOSE:'CLOSING'}[row.motion];
   if(!text.startsWith(prefix))throw Error(JSON.stringify({row,text}));
   const pressed=await page.locator('[aria-pressed="true"]').count();
   if(pressed!==1)throw Error('selector state not unique');
   n++;
  }
  await page.locator('#lo').uncheck();await page.locator('#lc').uncheck();
  await page.locator('[data-command="OFF"]').click();
  if(errors.length)throw Error(errors.join('\n'));
  await page.locator('svg').screenshot({path:'/tmp/transom-manual-m1-wiring.png'});
  const desktopOverflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
  if(desktopOverflow)throw Error('desktop horizontal overflow');
  await page.setViewportSize({width:390,height:844});
  // Table may scroll inside its own container, not the page.
  const mobileOverflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
  if(mobileOverflow)throw Error('mobile horizontal overflow');
  fs.writeFileSync(path.join(__dirname,'review_verification.json'),JSON.stringify({status:'PASS',ui_states:n,page_errors:errors,desktop_horizontal_overflow:false,mobile_horizontal_overflow:false,preview:'/tmp/transom-manual-m1-wiring.png',limitation:'Local display and ideal-state presentation, not physical hardware.'},null,2)+'\n');
  console.log(`PASS: ${n} UI states, no page errors or page overflow; screenshot /tmp/transom-manual-m1-wiring.png`);
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
