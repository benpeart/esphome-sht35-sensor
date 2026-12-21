"""Static checks of sht35-sensor.yaml. These do not replace `esphome config` (CI runs that), they catch
regressions in the decisions documented in the README without needing ESPHome installed."""
import re

from conftest import CONFIG, SECRETS_EXAMPLE, load_yaml, substitute


def test_board_and_pins(config):
    assert config["esp8266"]["board"] == "d1_mini"
    assert config["i2c"]["sda"] == "GPIO4"  # D2
    assert config["i2c"]["scl"] == "GPIO5"  # D1
    assert config["i2c"]["scan"] is True


def test_sht3xd_sensor(config):
    sht = next(s for s in config["sensor"] if s["platform"] == "sht3xd")
    assert sht["address"] in (0x44, 0x45)
    assert sht["update_interval"] == "60s"
    for key in ("temperature", "humidity"):
        window = sht[key]["filters"][0]["sliding_window_moving_average"]
        assert window["window_size"] == 5 and window["send_every"] == 1


def test_wifi_decisions(config):
    wifi = config["wifi"]
    assert wifi["power_save_mode"] == "none"
    assert not wifi.get("fast_connect"), "fast_connect is deliberately off (see README)"
    assert wifi["ssid"] == "!secret wifi_ssid"
    assert wifi["password"] == "!secret wifi_password"


def test_no_inline_secrets():
    text = CONFIG.read_text(encoding="utf-8")
    assert not re.search(r"^\s*(password|key|ssid)\s*:\s*[\"']?(?!!secret)\S", text, re.M)


def test_every_secret_is_in_the_example():
    example = load_yaml(SECRETS_EXAMPLE)
    used = set(re.findall(r"^[^#\n]*!secret\s+(\w+)", CONFIG.read_text(encoding="utf-8"), re.M))
    assert used, "config should reference at least the Wi-Fi secrets"
    assert used <= set(example), f"missing from secrets.yaml.example: {used - set(example)}"


def test_hardening_is_optional_and_documented_in_example():
    # api encryption / OTA password are commented out by default; the example must list their keys.
    text = SECRETS_EXAMPLE.read_text(encoding="utf-8")
    assert "api_key" in text and "ota_password" in text


def test_entity_names_resolve(config):
    subs = config["substitutions"]
    names = []
    for s in config["sensor"]:
        if s["platform"] == "sht3xd":
            names += [s["temperature"]["name"], s["humidity"]["name"]]
        else:
            names.append(s["name"])
    resolved = [substitute(n, subs) for n in names]
    assert len(resolved) == len(set(resolved)), "entity names must be unique"
    assert not any("${" in n for n in resolved)
    assert f"{subs['location']} Temperature" in resolved
    assert f"{subs['location']} Humidity" in resolved


def test_node_name_is_a_valid_hostname(config):
    assert re.fullmatch(r"[a-z0-9]([a-z0-9-]{0,22}[a-z0-9])?", config["substitutions"]["name"])
