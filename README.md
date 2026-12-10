[![Slack](https://img.shields.io/badge/slack-chat-green.svg)](https://join.slack.com/t/auroraambientlighting/shared_invite/zt-sib46ode-0rE3GqXFEcHd_H_y_nG~oA) 

![Aurora Example](https://github.com/AndrewMohawk/Aurora/raw/master/github/Aurora_Ambient_Light_test_video.gif)

# Aurora (maintained fork)

> This is **[nick-renard/Aurora](https://github.com/nick-renard/Aurora)**, a maintained fork of
> [AndrewMohawk/Aurora](https://github.com/AndrewMohawk/Aurora). The upstream project is no longer
> actively maintained. This fork adds fixes and extra HTTP endpoints, and is the version the
> **Home Assistant integration** targets.

Aurora is an ambient light system built with an HDMI switch, an HDMI capture card, a Raspberry Pi and an LED strip. There is a full writeup of how this came to be at https://www.andrewmohawk.com/2021/05/25/aurora-ambient-lighting/ and a build guide at https://www.andrewmohawk.com/2021/05/24/aurora-how-to-build/

## 🏠 Home Assistant integration

Control Aurora from Home Assistant with **[Aurora Ambient Lights](https://github.com/nick-renard/ha-aurora-ambient-lights)** (HACS / Marketplace):

- 💡 **Light entity** — on/off, plus every extension/effect on the Pi as a native `effect_list`.
- 🎛️ **Live configuration** — pixel counts, dark threshold, gamma and HDMI brightness/saturation/contrast/hue. Change them from Home Assistant and they apply **instantly**; values are read live from the Pi.
- 🔁 **Restart Aurora** button — restarts the `aurora` service.

**This integration requires this fork**, because it uses the endpoints added here (the upstream AndrewMohawk version lacks them):

| Endpoint | Purpose |
|---|---|
| `GET /get_config` | Returns current settings as JSON |
| `POST /update_aurora_config` | Set HDMI / gamma / dark threshold live (and save) |
| `POST /restart` | Restart the Aurora service |
| `POST /update_LED_config` | Pixel counts (applied live) |

### Install the HA side
In Home Assistant: **HACS → Integrations → ⋮ → Custom repositories** → add
`https://github.com/nick-renard/ha-aurora-ambient-lights` (category: Integration), install, restart.
Then **Settings → Devices & Services → Add Integration → Aurora Ambient Lights** and enter the Pi's IP.

# Help
Feel free to submit PRs for the project to improve the code base or add your own visualisations. Please remember to update the VERSION when you are doing a new PR. If you *need* help with any part of the project feel free to email or you can join the gitter at https://gitter.im/AuroraAmbientLighting/community 

# Extending
While the documentation for extending and building your own hasnt been fully written up, the TL;DR is to copy the example extenion in the `extensions` folder, change the metadata and restart Aurora with `sudo service aurora restart`, once it has picked up the new file you can simply make changes and then click load extension in the main interface. 

Please note when changing your `visualise` function you need to make it non-locking or the interface will not be able to communicate with it. The interface will pause for 0.01s before running visualise() again between each run

# Install
The install for this requires a hardware and software setup. You can follow the install guide at https://www.andrewmohawk.com/2021/05/24/aurora-how-to-build/ 

The flow diagram looks as follows:
![Aurora Flow diagram](https://www.andrewmohawk.com/wp-content/uploads/2021/05/Aurora-Flow-Diagram.png)

For just grabbing the software, use this fork's installer (it clones **nick-renard/Aurora**):
```
wget https://raw.githubusercontent.com/nick-renard/Aurora/master/install.sh -O - | sudo /bin/bash
```

# Extra LED effects (this fork)

Beyond the original extensions, this fork adds some LED-only ambient effects:

- **Aurora Solid Rainbow Fade** — the whole strip is one colour that smoothly fades through the spectrum together (vs. *Aurora Rainbow*, which spreads the spectrum around the strip).
- **Aurora Color Wipe** — a bright coloured comet with a fading tail sweeps around the strip.
- **Aurora Breathing** — a gentle whole-strip breathing glow (warm amber).
- **Aurora Candle Flicker** — warm candle-light shimmer across the LEDs.
- **Aurora Fireplace** — dancing red/orange/yellow flames (a richer, fire-coloured version).

They appear in the extension list like any other effect (restart Aurora once after pulling so it discovers the new files).
