# ESPHome SHT35 temperature and humidity sensor

A small ESPHome device: a WeMos/Lolin **D1 mini (ESP8266)** reading an **SHT35 (SHT3x-DIS) I2C temperature and
humidity module** and reporting to **Home Assistant** over the ESPHome native API. A parametric, 3D-printable,
ventilated enclosure is included.

- Temperature and humidity every 60 s, smoothed with a 5-sample moving average
- Wi-Fi signal and uptime diagnostics
- No cloud, no MQTT broker needed
- One YAML file, no custom components
- Vented enclosure that keeps the sensor away from the D1 mini's heat (see [docs/enclosure.md](docs/enclosure.md))

> **Status:** the firmware compiles, flashes and boots, and joins Wi-Fi. It has **not yet been tested with the sensor
> attached**: on the first boot nothing was wired, so `sht3xd` correctly reported a failure. The enclosure has not been
> printed. See [Status and open items](#status-and-open-items).

## Hardware

| Part | Notes |
|---|---|
| WeMos / Lolin D1 mini (ESP8266EX, 4 MB flash) | Any ESP8266 board works; change `esp8266: board:` and the I2C pins if it is not a D1 mini |
| SHT35 I2C temperature and humidity module | Sold by JESSINIE (Amazon ASIN B0HP9VS47D). Bare 12 x 12 mm board with a 4-pin 2.54 mm header |
| D1 mini protoboard shield (perfboard) | A 4-pin header is soldered to the perfboard and wire-wrapped to the D1 mini pins; a short 4-wire cable (for example Dupont leads) runs from it to the sensor module |
| Micro-USB cable and a 5 V USB charger (1 A is plenty) | The board draws roughly 70-80 mA on average and about 300 mA peaks while transmitting |
| 3D-printed enclosure (optional) | Files in [`enclosure/`](enclosure/) |

| WeMos / Lolin D1 mini (top) | SHT35 module |
|:---:|:---:|
| <img src="docs/images/D1-Mini-top.jpg" alt="WeMos D1 mini, top view" width="320"> | <img src="docs/images/SHT35.jpg" alt="SHT35 temperature and humidity module" width="320"> |

Module specifications, from the seller's listing (not independently measured):

| Spec | Value |
|---|---|
| Sensor | SHT35, I2C. The board's silkscreen reads "SHT3X-DIS", which does not by itself tell the SHT35 grade from an SHT30 |
| Supply | 2.4-5.5 V (3.3 V from the D1 mini is fine) |
| Temperature | -40 to 125 C, listed accuracy +/-0.2 C |
| Humidity | 0-100 % RH, listed accuracy +/-1.5 % RH |
| Size | 12 x 12 mm, two mounting holes, 4-pin header |
| I2C address | Not stated in the listing. SHT3x parts answer at `0x44`, or `0x45` with the address pin pulled high; the I2C scan in the log shows which |
| Pull-ups | The board has SMD parts beside SCL and SDA that are probably pull-ups, but this is not confirmed |

## Wiring

| Module pin | Signal | D1 mini pin | ESP8266 GPIO |
|---|---|---|---|
| `VCC` | 3.3 V | `3V3` | - |
| `GND` | Ground | `G` | - |
| `SDA` | I2C data | `D2` | GPIO4 |
| `SCL` | I2C clock | `D1` | GPIO5 |

GPIO4/GPIO5 are the ESP8266's default I2C pins. The silkscreen order on the module differs between the two faces
(front: SCL, SDA, GND, VCC; back: VCC, GND, SDA, SCL), so check each pin by its label. If the I2C scan finds nothing
and the wiring is right, add 4.7-10 k pull-up resistors from SDA and SCL to 3V3.

## Quick start

1. Install [ESPHome](https://esphome.io/guides/installing_esphome/) (the config was built with **2026.12.1**), or use
   the ESPHome dashboard add-on or container.
2. Copy `secrets.yaml.example` to `secrets.yaml` and fill in your **2.4 GHz** Wi-Fi name and password.
3. Optional: set `location:` in `sht35-sensor.yaml` (it prefixes the entity names, for example "Basement Temperature").
4. Validate, build and flash over USB the first time:

   ```bash
   esphome config sht35-sensor.yaml
   esphome run sht35-sensor.yaml --device COM7     # use your serial port (Linux: /dev/ttyUSB0)
   ```

   Later updates go over Wi-Fi (`esphome run sht35-sensor.yaml`, or Install in the dashboard).
5. Wire the sensor (see above) and power the board **after** wiring. The sensor does not retry once it has failed.
6. Open the log (`esphome logs sht35-sensor.yaml`). It should report an I2C device at address `0x44` (or `0x45`), then
   temperature and humidity readings.
7. In Home Assistant, go to Settings > Devices & services. The ESPHome device is discovered automatically.

More detail: [docs/flashing.md](docs/flashing.md) (including a raw `esptool` path and flash backup) and
[docs/troubleshooting.md](docs/troubleshooting.md).

## Configuration

`sht35-sensor.yaml` exposes these substitutions at the top of the file:

| Substitution | Default | Meaning |
|---|---|---|
| `name` | `sht35-sensor` | Device hostname / ESPHome node name |
| `friendly_name` | `SHT35 Sensor` | Name in Home Assistant and prefix of the diagnostic entities |
| `location` | `Basement` | Prefix of the temperature and humidity entity names |

Entities created: `<location> Temperature`, `<location> Humidity`, `<friendly_name> Wi-Fi Signal`,
`<friendly_name> Uptime`.

Optional hardening is included as comments in the YAML: API encryption and an OTA password. They were not enabled in the
flashed build, because the device sits on a separate IoT network.

## Enclosure

[`enclosure/`](enclosure/) holds a two-part printable box (base and friction-fit lid) that is designed around the
D1 mini protoboard shield and this sensor module:

- Four standoffs on the shield's corner mounting holes (M2 self-tapping screws), and four domed (hemispherical) feet that lift the box off
  the surface, so air also moves under the board.
- A baffle splits the box into a D1 mini bay and a sensor bay, so the sensor does not read the ESP8266's heat. The module
  lies flat on two standoffs and is screwed down through its two mounting holes, in its own vented bay, and its cable passes through a notch in the baffle.
- Vent slots in the floor, walls and lid of both bays, and a USB cutout.
- Every dimension is a named parameter in the SolidCraft design file (`sht35-enclosure.sc`).

| Shield as built, top | Shield as built, underside |
|:---:|:---:|
| <img src="docs/images/shield-top.jpg" alt="D1 mini on the protoboard shield with the sensor header, top view" width="320"> | <img src="docs/images/shield-bottom.jpg" alt="Shield as built, underside" width="320"> |

Details, parameters and print notes: [docs/enclosure.md](docs/enclosure.md). The enclosure is a first draft: it has been
checked for geometry in CAD but not printed or test-fitted.

## Why an SHT3x and not a DHT22 or DHT11

For an ESP8266 the SHT3x family is the better fit: I2C is more robust than the timing-sensitive single-wire DHT
protocol while Wi-Fi is busy, accuracy is several times better than a DHT22, and the usable range reaches -40 C (a
DHT11 only covers 0-50 C and reads whole degrees). The ESPHome `sht3xd` platform covers the SHT30, SHT31 and SHT35.

## Status and open items

Verified:

- The firmware config, as first written for an SHT30 probe, validated with `esphome config`, compiled (about 31.5 % flash
  and 35.9 % RAM on the D1 mini) and was flashed over USB with `esptool`, hash-verified. The board boots and joins Wi-Fi on
  the strongest access point.
- The enclosure geometry in CAD: each build step matched its calculated volume, and the box resizes correctly when
  parameters change.

Not yet verified:

- The config after the rename to `sht35-sensor`: it passes `esphome config`, and was compiled and flashed on 2026-12-19 (boots and joins Wi-Fi).
- Readings with the SHT35 module actually attached, which address it answers at, and whether the pull-ups on the module
  are enough.
- The seller's accuracy claims, and that the chip is a true SHT35 rather than an SHT30.
- Any print or fit of the enclosure, including the lid tolerance, the standoff and USB positions (estimated from a photo),
  and the sensor bay's real effect on readings compared with a reference thermometer.

Ideas: enable API encryption and an OTA password, add a second module on address `0x45`.

## Development and tests

```bash
pip install -r requirements-dev.txt
pytest                      # offline checks, about a second
pip install -r requirements-esphome.txt
cp secrets.yaml.example secrets.yaml && esphome config sht35-sensor.yaml
```

The tests check the YAML against the documented design decisions, that the docs' links, images and defaults match the
repository, that no secrets or private details are committed, and that the enclosure exports are well formed. GitHub
Actions (`.github/workflows/ci.yml`) runs them on every push and pull request, and also runs `esphome config` and
`esphome compile` with the example secrets. The tests cannot check the hardware: the I2C scan and the readings have to be
checked on the device.

## License

[MIT](LICENSE)
