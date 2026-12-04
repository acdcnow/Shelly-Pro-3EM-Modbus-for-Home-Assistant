# Shelly Pro 3EM (Modbus)

Read the **Shelly Pro 3EM** and **Shelly Pro 3EM-400** energy meters over
**Modbus TCP** (port 502) and bring every measurement, energy value and error
flag into Home Assistant.

The integration is configured completely in the UI and detects automatically
whether the meter runs the triphase profile (one `EM` component) or the
monophase profile (three `EM1` components).

> This integration is not affiliated with Allterco Robotics. *Shelly* is a
> trademark of Allterco Robotics.

## At a glance

- **UI configuration** for host, port and Modbus unit ID, with a reconfigure step
  and an options flow for the polling interval, the timeout and the entity groups
- **Automatic profile detection** for the `triphase` and `monophase` profiles
- **Device identity from the device**: MAC address, model code and device name are
  read from the registers, so the meter is identified by its serial number instead
  of its IP address
- **Per phase measurements**: voltage, current, active power, apparent power,
  power factor and frequency
- **Energies** for the energy dashboard: active, returned, reactive and fundamental
  energy per phase and as totals
- **Error flags**: meter errors, phase sequence error, neutral conductor errors and
  the overvoltage, overcurrent and overpower alarms per phase
- **Diagnostics** with the device information, the current register values and the
  blocks that could not be read
- **Translations** into English and German

## Requirements

| Requirement | Value |
| --- | --- |
| Home Assistant | 2026.9 or newer |
| Marketplace | Home Assistant 2026.11 or newer, for installation through the Marketplace |
| Shelly firmware | 1.1.0 or newer (Modbus support for the Pro 3EM) |
| Device setting | *Modbus TCP* enabled in the device web interface |
| Network | Port 502 reachable from the Home Assistant host |

## Installation

### Marketplace

The Marketplace is part of Home Assistant 2026.11 and newer.

1. Open the Marketplace in Home Assistant.
2. Search for **Shelly Pro 3EM** and install the integration.
3. Restart Home Assistant when asked.

If the repository is not in the catalog yet, add it as a custom repository from
its link in the Marketplace.

### Manual

Copy the folder `custom_components/shelly_pro_3em_modbus` into the
`custom_components` folder of your Home Assistant configuration and restart Home
Assistant.

## Configuration

**Settings** > **Devices & services** > **Add integration** > **Shelly Pro 3EM
(Modbus)**, then enter host, port and unit ID. The integration reads the device
information registers and refuses to set up if the device does not answer or if
it is not a Shelly device with an energy meter component.

## Compatibility

Version **1.0.3** is ready for **Home Assistant 2026.12** and requires
**Home Assistant 2026.9 or newer**. It declares the Marketplace category and
connectivity metadata and raises `UpdateFailedUnreachable` for a meter that cannot
be reached.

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
