# Flashing the D1 mini

The first flash has to be over USB. After that the device can be updated over Wi-Fi (OTA).

## Option 1: ESPHome does it all (simplest)

```bash
esphome run sht35-sensor.yaml --device COM7
```

ESPHome builds, writes and then opens the log. Replace `COM7` with your port (Windows: Device Manager > Ports; Linux
`/dev/ttyUSB0`; macOS `/dev/cu.usbserial-*`). If the board does not appear, try another cable: many micro-USB cables are
charge-only.

## Option 2: build, then write with `esptool`

Build only:

```bash
esphome compile sht35-sensor.yaml
```

The output is `.esphome/build/sht35-sensor/.pioenvs/sht35-sensor/firmware.factory.bin` (about 333 KB). If you build in
a container, copy that file out. Then:

```bash
# 1. Identify the chip (expect ESP8266EX, 4MB flash)
python -m esptool --chip esp8266 --port COM7 --baud 115200 flash_id

# 2. Optional but recommended: back up the existing flash first (about 100 s at 460800 baud)
python -m esptool --chip esp8266 --port COM7 --baud 460800 read_flash 0x0 0x400000 flash-backup.bin

# 3. Write the factory image at 0x0
python -m esptool --chip esp8266 --port COM7 --baud 460800 write_flash --flash_size detect 0x0 firmware.factory.bin

# 4. Verify
python -m esptool --chip esp8266 --port COM7 --baud 460800 verify_flash 0x0 firmware.factory.bin
```

Notes:

- The `esptool` used here (4.14.0) takes underscored command names: `flash_id`, `write_flash`, `read_flash`,
  `verify_flash`, `chip_id`. Hyphenated names such as `chip-id` were rejected by this version.
- A flash backup can contain the previous firmware's Wi-Fi credentials. Keep it out of git (`*.bin` and `backups/` are
  git-ignored).
- Do not run `erase_flash` unless you need to; it is not required for this device.

## Reading the boot log over USB

```bash
esphome logs sht35-sensor.yaml --device COM7
```

With the SHT35 module attached the log should contain a line reporting an I2C device found at address `0x44` (or `0x45`;
the exact prefix depends on the ESPHome version), followed by temperature and humidity values every 60 s. This has not
yet been confirmed on real hardware with the module attached.

## Updating later (OTA)

```bash
esphome run sht35-sensor.yaml
```

or choose Install in the ESPHome dashboard. If the API or OTA password is enabled, the same secrets must be present in
`secrets.yaml`.

If the device is already running firmware built from this config under its earlier name (`sht30-probe`), the renamed
config (`sht35-sensor`) is a different ESPHome node. Flash it once over USB, or over Wi-Fi by pointing `--device` at the
old device's address. Home Assistant will then show it as a new device, and the old entry can be deleted.

## Rolling back

To restore the board's previous contents, write the backup image from step 2 back at `0x0`.
