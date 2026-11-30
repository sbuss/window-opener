// Enclosure visibility is independent of drivetrain and surrounding structure.
export function enclosureVisibility(name,{walls,lid,structure}){
  if(!['ASA_Main_tray','ASA_Main_tray_cutaway','ASA_Roof_bridge','ASA_Roof_cutaway'].includes(name))return null;
  if(!structure)return false;
  return {ASA_Main_tray:walls,ASA_Main_tray_cutaway:!walls,
    ASA_Roof_bridge:lid,ASA_Roof_cutaway:false}[name];
}
