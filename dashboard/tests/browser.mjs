import {chromium} from "playwright";
import AxeBuilder from "@axe-core/playwright";
import assert from "node:assert/strict";
import {mkdirSync} from "node:fs";

const origin=process.env.BARNSKOJ_DASHBOARD_ORIGIN||"http://127.0.0.1:8765/dashboard/";
const shots=process.env.BARNSKOJ_DASHBOARD_SCREENSHOTS||"screenshots";
mkdirSync(shots,{recursive:true});
const browser=await chromium.launch();
let failures=[];
try{
 for(const [name,width,height] of [["mobile-320",320,740],["mobile-375",375,812],["tablet-768",768,1024],["tablet-1024",1024,768],["desktop-1440",1440,900]]){
  const context=await browser.newContext({viewport:{width,height},reducedMotion:"reduce"});
  const page=await context.newPage();
  try{
   await page.goto(origin,{waitUntil:"networkidle"});
   await assert.equal(await page.locator("#page-title").innerText(),"Översikt");
   assert.match(await page.locator("body").innerText(),/485/);
   assert.match(await page.locator("#gate-detail").innerText(),/0 \/ 526/);
   assert.equal(await page.locator(".record").count(),30);
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth),false,"horizontal viewport overflow");
   if(width<841){
    assert.equal(await page.locator("#sidebar").evaluate(el=>el.inert),true,"closed off-screen menu must not take keyboard focus");
    await page.locator("#menu").click();
    assert.equal(await page.locator("#sidebar").evaluate(el=>el.inert),false,"opened mobile menu must be keyboard accessible");
   }
   await page.locator('[data-lane="research"]').click();
   if(width<841)assert.equal(await page.locator("#sidebar").evaluate(el=>el.inert),true,"menu must become inert after navigation");
   assert.equal(await page.locator("#page-title").innerText(),"Research");
   await page.locator("#search").fill("Gobo");
   assert.match(await page.locator(".record").first().innerText(),/Gobo/);
   await page.locator("#search").fill("");
   await page.locator('.modes [data-mode="MAP"]').click();
   assert.match(await page.locator("#detail").innerText(),/relationer|CATALOG|EDITORIAL/i);
   await page.locator('.modes [data-mode="AUDIT"]').click();
   assert.match(await page.locator("#detail").innerText(),/Källrevision/);
   if(width<841)await page.locator("#menu").click();
   await page.locator('[data-lane="production"]').click();
   assert.match(await page.locator("#page-title").innerText(),/Produktion/);
   await page.screenshot({path:`${shots}/${name}.png`,fullPage:true});
   const results=await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]).analyze();
   assert.deepEqual(results.violations.map(v=>({id:v.id,targets:v.nodes.map(n=>n.target)})),[],"axe violations");
   console.log("PASS",name);
  }catch(e){failures.push(name+": "+(e.stack||e));console.error("FAIL",name,e);}
  finally{await context.close();}
 }
 const context=await browser.newContext();
 const page=await context.newPage();
 await page.goto(origin);
 await page.keyboard.press("Tab");
 assert.equal(await page.evaluate(()=>document.activeElement?.textContent?.trim()),"Hoppa till innehåll");
 await context.close();
 console.log("PASS keyboard skip link");
}finally{await browser.close();}
if(failures.length)throw Error(failures.join("\n\n"));
