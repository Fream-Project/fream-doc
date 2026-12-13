# Client on Linux

The Fream client is available as an AppImage and as an RPM package. The AppImage is mainly meant for handhelds with an immutable base system, where packages cannot be installed permanently, and for distributions without RPM packages. The RPM package is the recommended way to install.

## AppImage

```bash
chmod +x Fream_0.7.0_amd64.AppImage
./Fream_0.7.0_amd64.AppImage
```

## RPM

```bash
sudo dnf install ./Fream-0.7.0-1.x86_64.rpm
```

The package installs GStreamer, the required plugins and the PipeWire integration as dependencies. As recommended packages dnf also installs the 32 bit versions of FreeType, the Vulkan loader and the Mesa Vulkan drivers, which 32 bit Windows games under Proton need. A proprietary graphics driver ships its 32 bit libraries in a separate package that must be installed to match the installed driver version.

## First start

1. Enter the server address, for example `http://192.168.1.10:8080` or `https://fream.example.org`. The client checks that it is a Fream server.
2. Log in with name and password, through an SSO provider or with **Quick Connect**. If registration is open, a new account can be created.
3. Choose a storage folder in the **Settings**. The client stores all data there, separated by server and user.

## Quick Connect

Quick Connect logs in devices by code.

1. The new device shows a code with six characters for Quick Connect.
2. On a device that is already logged in, click **Quick Connect** and enter the code.
3. Confirm the device name. The new device should then be logged in.

The right `account.quickconnect.approve` controls which user may use Quick Connect.

## Data locations

| Location | Content |
|---|---|
| `<storage>/<server_address>/<user_id>/` | Games, prefixes, runtimes, save state and game logs |
| `<storage>/Client/logs/` | Logs of the client by kind, for example `stream/` for Remote Play and screen sharing |
| `device.json` in the config folder of the app | ID and name of the device, the same for all users and servers |
| `~/.config/fream/` | Token for the screen sharing portal |

## Start options

| Option | Effect |
|---|---|
| `--safe-mode` or `FREAM_SAFE_MODE=1` | Starts without plugins of the levels ui and native, for example when a plugin blocks the client |

## Virtual LAN and controllers

When joining a lobby for the first time, the system asks for the password through polkit. Fream then creates the network device `fream0` and allows virtual controllers through `/dev/uinput`. Both are required for multiplayer and Remote Play.

<!-- page nav -->

---

[‹ Server on Linux](server-linux.md) · [Contents](../README.md) · [Build from source ›](from-source.md) · [Deutsch](../../de/installation/client-linux.md)
