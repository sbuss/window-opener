# Electrical and fit checks

The current design uses stock modules. Detailed force/shaft/spring calculations remain in[the mechanical load screen](../mechanical/output/load_screen.json);the motor,shaft,wheel and preload are unchanged.

## Motor current

The SMC24v12 has a3milliohm shunt. The published SDK converts current-limit code to milliamps as:

```text
voltage = floor(code *65536 /3200)
current_mA = floor(max(0,voltage-offset)*scale /3 /3200)
```

The USB setup tool reads and preserves that board's calibration,then chooses the largest code at or below4000mA. With published default calibration993/8057,code281represents3995mA. This is a nominal conversion,not a tolerance guarantee. Verify the actual chop and digital current readings on the bench.

The measured opening load remains3L-equivalent rope tension,with the documented motor/traction assumptions. About3.09A startup and roughly1.16A running remain the motor-sizing estimates. The stock-controller change does not gear the motor down or alter the full-speed30–35s operating goal. The40s runtime watchdog is retained;actual49-turn stroke time must be measured.

## Power and transient budget

The external11.5A adapter's conservative50% derated capacity is5.75A. Budget4A motor plus0.4A auxiliary at12V. A5A fuse remains upstream. The5V regulator allows a0.6A/3W logic peak budget;at85% assumed efficiency its loss would be0.53W. Manufacturer hot derating and real waveform measurements govern operation.

The SMC has local input capacitors. A retained18V-standoff bidirectionalTVS is placed at its power terminals;the specified29.2V clamp-test value is below36V regulator and40V SMC maximum inputs. That comparison does not prove protection against arbitrary regeneration or lead inductance;check the real bus during starting/stopping and follow the vendor power-supply guidance.

## Mechanical packaging and updates

The shell remains98x158x75.85mm. Stock mounting-hole axes,screw/nut stacks,populated/solder keepouts,representative cables,USB access,lid extraction and differential ASA/FR4 expansion are independently audited against the saved native model. Full-stall load cases remain in the mechanical report. Physical creep,fastener preload and received-part variation are not certified by the CAD.

M6's actual compiled partition table has two3,866,624-byte application slots. Release checks verify both slots,the8MB merged-image offsets,source/binary hashes andRSA signature acceptance/rejection. OTA stops and acknowledges the motor before flashing;the SMC timeout remains independent. Actual wireless update,rollback,Google Home and hot-room tests remain[commissioning](COMMISSIONING.md).
