<p align="center">
  <img src="custom_components/shelly_pro_3em_modbus/brand/logo.png" alt="Shelly Pro 3EM (Modbus)" width="420">
</p>

# Shelly Pro 3EM (Modbus)

A custom [Home Assistant](https://www.home-assistant.io/) integration for the
**Shelly Pro 3EM** and **Shelly Pro 3EM-400** energy meters that talks to the
device over **Modbus TCP** (port 502).

The integration is configured completely in the UI, reads the registers that
Allterco Robotics documents for the `EM`, `EMData`, `EM1` and `EM1Data`
components and creates a device with all measurements, energies and error flags.

> This integration is not affiliated with Allterco Robotics. *Shelly* is a
> trademark of Allterco Robotics.

## Features

- **UI configuration** — host, port, Modbus unit ID; no YAML needed
- **Reconfigure and options flow** — change the connection, the polling interval,
  the timeout and which entity groups are created
- **Automatic profile detection** — the `triphase` profile (one `EM` component) and
  the `monophase` profile (three `EM1` components) are detected automatically
- **Device information from the device** — MAC address, model code and device name
  are read from the registers, so the device is identified by its serial number
  instead of its IP address
- **Per phase measurements** — voltage, current, active power, apparent power,
  power factor and frequency for each phase
- **Energies** — active, returned, reactive and fundamental energy per phase plus
  the totals, ready for the energy dashboard
- **Error flags** — meter errors, phase sequence error, neutral conductor errors
  and the overvoltage/overcurrent/overpower alarms per phase
- **Diagnostics** — downloadable diagnostics with the device information, the
  current register values and the blocks that could not be read
- **Translations** — English and German

## Requirements

| Requirement | Value |
| --- | --- |
| Home Assistant | 2026.9 or newer |
| Shelly firmware | 1.1.0 or newer (Modbus support for the Pro 3EM) |
| Device setting | *Modbus TCP* enabled in the device web interface |
| Network | Port 502 reachable from the Home Assistant host |

## Installation

1. Open HACS and choose **Integrations**.
2. Open the three dot menu and choose **Custom repositories**.
3. Add `https://github.com/acdcnow/Shelly-Pro-3EM-Modbus-for-Home-Assistant` as
   repository with the category **Integration**.
4. Search for *Shelly Pro 3EM* in HACS, install it and restart Home Assistant.

## Configuration

**Settings → Devices & services → Add integration → Shelly Pro 3EM (Modbus)**,
then enter host, port and unit ID. The integration reads the device information
registers and refuses to set up if the device does not answer or if it is not a
Shelly device with an energy meter component.

## Full documentation

The [README](https://github.com/acdcnow/Shelly-Pro-3EM-Modbus-for-Home-Assistant#readme)
covers the entity list, the register map, the byte order and troubleshooting.

## Issues

Report problems on the
[issue tracker](https://github.com/acdcnow/Shelly-Pro-3EM-Modbus-for-Home-Assistant/issues)
with debug logging enabled:

```yaml
logger:
  default: info
  logs:
    custom_components.shelly_pro_3em_modbus: debug
```
