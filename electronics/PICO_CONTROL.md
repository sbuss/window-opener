# Reusing a Lutron Pico

Keep the opener on Matter over Wi-Fi. No Zigbee or Clear Connect radio is added to the opener. The selected route is Pico → existing Caséta Smart Hub → Home Assistant → Matter opener. TaHoma is not required for this path.

After Home Assistant is installed:

1. Confirm the Lutron hub model. Home Assistant supports the standard L-BDG2-WH and L-BDGPRO2-WH; a Pro upgrade is unnecessary for this integration.
2. Add the native Lutron Caséta integration and pair the chosen Pico with that hub. Choose a dedicated Pico, or existing lighting commands may also operate when its buttons are pressed.
3. Add the Matter integration and its Matter Server. Share the transom from Google Home to Home Assistant using a new Matter pairing code; do not factory-reset an already commissioned opener.
4. In the automation editor, select the discovered Pico's button-press device triggers. Map top/up to `cover.open_cover`, bottom/down to `cover.close_cover`, and centre to `cover.stop_cover`, targeting the transom entity. For a two-button Pico, choose an available gesture deliberately for STOP; a three/five-button Pico is easier to label.
5. Use press events, not an automatic retry or hold loop. Test each action, including STOP while moving, loss of Home Assistant connectivity and recovery. A network stop cannot replace unplugging power when the network is unavailable.

This integration is planned, not installed or tested: no Home Assistant instance or confirmed hub model was supplied. Google Home/phone control can be commissioned first. The custom development Matter identity still requires the Google setup described in INSTALL.md.

Sources: [Home Assistant Caséta support and Pico triggers](https://www.home-assistant.io/integrations/lutron_caseta/), [Matter and sharing from another controller](https://www.home-assistant.io/integrations/matter/), [Lutron Clear Connect and Smart Hub](https://support.lutron.com/us/en/product/casetawireless/article/product-selection/What-is-the-Caseta-Smart-Hub-and-when-do-I-need-one).
