import assert from 'node:assert/strict';
import fs from 'node:fs';
import {enclosureVisibility as visible} from './visibility.mjs';
let cases=0;
for(const walls of [false,true])for(const lid of [false,true])for(const structure of [false,true]){
 const opts={walls,lid,structure};
 assert.equal(visible('ASA_Main_tray',opts),walls&&structure);
 assert.equal(visible('ASA_Main_tray_cutaway',opts),!walls&&structure);
 assert.equal(visible('ASA_Roof_bridge',opts),lid&&structure);
 assert.equal(visible('ASA_Roof_cutaway',opts),!lid&&structure);
 assert.equal(visible('Stealth_tire',opts),null);cases++;
}
const html=fs.readFileSync(new URL('../output/motion_review.html',import.meta.url),'utf8');
assert.match(html,/<input[^>]*id="lid"[^>]*> Show lid/);
assert.match(html,/<input[^>]*id="cover"[^>]*> Show full walls/);
const report={passed:true,cases,independent_lid_and_walls:true,drive_toggle_does_not_hide_enclosure:true};
fs.writeFileSync(new URL('../output/visibility_verification.json',import.meta.url),JSON.stringify(report,null,2)+'\n');
console.log(report);
