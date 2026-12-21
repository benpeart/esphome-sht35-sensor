# Troubleshooting

## Log shows `Write failed ... err=2` and `sht3xd.sensor was marked as failed`

Nothing answered on I2C. This happens when the module is not connected, is wired wrongly, or was connected after boot
(the component does not retry once it has failed).

Check, in order:

1. Wiring: `VCC` to `3V3`, `GND` to `G`, `SDA` to `D2`, `SCL` to `D1`. A swapped SDA/SCL is the commonest mistake, and
   the silkscreen order differs between the module's two faces (front: SCL, SDA, GND, VCC; back: VCC, GND, SDA, SCL).
2. Every wire-wrap or solder joint is solid and the wires are not touching their neighbours on the perfboard.
3. Power-cycle the board **with the module attached**.
4. Look in the log for an I2C device found at address `0x44` (`i2c: scan: true` is enabled). If it reports `0x45`
   instead, set `address: 0x45` for the sensor.
5. If nothing is found at all, confirm the module gets 3.3 V, keep the wires short, and try adding 4.7-10 k pull-ups
   from SDA and SCL to 3V3 (the module's own pull-ups are not confirmed).

## `Serial number read failed, continuing without it (clone or non-standard sensor)`

A warning, not an error, when the sensor does answer. Some SHT3x modules and clones do not support the serial-number
command. Readings still work.

## `Last reset too quick; invoke in 5 restarts`

ESPHome's safe-mode counter. It appears if the board resets several times in quick succession, for example while
flashing and rebooting repeatedly. After five rapid restarts the device boots into safe mode (Wi-Fi and OTA only). Let it
run for a minute, or flash again, to clear it.

## Readings drift or look wrong

- The SHT3x self-heats slightly if it is sampled very often, and the D1 mini warms anything close to it. Keep the module
  away from the ESP8266 (the enclosure puts it in a separate vented bay) and keep `update_interval` at 30 s or more.
  Readings that run a few degrees high that fall when the sensor is moved away from the board are this effect.
- This is a bare module with an open sensor: it has no cap or housing, so condensation, frost, dust and spray reach the
  chip directly. Keep it in a dry, ventilated place.
- A blocked enclosure traps heat. Keep the vent slots clear, and stand the box on its feet on a hard surface so air can
  reach the floor slots.
- Mislabelled or counterfeit SHT3x parts exist, and the board's "SHT3X-DIS" marking does not identify the grade. A fixed
  offset is normal; compare against a reference.
- The SHT3x has an on-chip heater that can dry out a condensed sensor. ESPHome's `sht3xd` platform has a
  `heater_enabled` option (it resolved to `false` in the validated config). See the ESPHome `sht3xd` documentation
  before enabling it; it also warms the temperature reading.

## Device does not appear in Home Assistant

- It must be on the same network as Home Assistant (or mDNS must be reachable across VLANs).
- In Settings > Devices & services, look under Discovered. Otherwise add the ESPHome integration manually using the
  device's hostname `sht35-sensor.local` or its IP address.
- Check the serial log for `Connected` under Wi-Fi.

## ESP8266 will not join Wi-Fi

- It supports **2.4 GHz only**.
- Check `secrets.yaml` for typos (SSID and password are case sensitive).
- This config does not use `fast_connect` on purpose: ESPHome scans and joins the strongest access point. With
  `fast_connect` the ESP picks the first AP it finds.

## `esptool` errors

- `invalid choice: 'chip-id'` or similar: use underscores (`chip_id`, `flash_id`, `write_flash`).
- `Failed to connect`: try another cable and port, hold the board's flash button (if any) while starting, or lower the
  baud rate to 115200.
- Windows console encoding errors when printing serial text: set `PYTHONIOENCODING=utf-8` and decode with
  `errors='ignore'`.
