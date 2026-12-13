# Requirements

## Server

| Component | Requirement |
|---|---|
| Operating system | Linux (tested) |
| Java | Java 26 (JDK or JRE) |
| Tools | `bash`, `tar`, `gzip` and the core utilities (`split`, `sha256sum`, `find`, `awk`, `wc`) for packing games on the server, present on most distributions |
| Memory | 2 GB for small installations, more for many users and large scans |
| Disk space | Space for all games as chunks and for media such as covers, trailers, profile media, saves and runtimes |
| Network | One TCP port for HTTP, 8080 by default |

The server stores its data in the working directory and in a media folder.

| Path | Content |
|---|---|
| `data/freamdb.mv.db` | Database (H2) |
| `data/jwt.secret` | Key for signing login tokens, created on the first start |
| `plugins/` | Installed plugins, uploads, backups and trusted keys |
| Setting `fream_data_root_path` | Media such as covers, trailers, profile media, attachments, saves and runtimes, default `/opt/fream/data` |
| Library folders | The games in chunks |

## Sandbox

Plugins run foreign programs on the server only in a sandbox. Without it they cannot do so. The settings page of the admin panel shows what the server currently supports.

| Component | Purpose |
|---|---|
| bubblewrap (`bwrap`) and user namespaces | The sandbox itself, required |
| Sandbox user | When the server runs as root, sandboxed programs run as this user, setting `sandbox_user`, default `fream-sandbox`. Create it with `useradd --system --no-create-home --shell /usr/sbin/nologin fream-sandbox`. |
| `setpriv` (package `util-linux`) | Changes to the sandbox user when the server runs as root |
| systemd 254 or newer | Memory and CPU limits through `systemd-run --scope` |
| Xvfb | Virtual display for programs with a window |
| bubblewrap 0.11 and Linux 5.11 or newer | Overlays, folders a program may write to while they stay unchanged on the server |

In the sandbox a program sees only `/usr`, `/etc`, `/sys` and the system library folders read only, empty temporary folders and the folders its job mounts. It has no network unless the job asks for it and never runs as root.

| Environment | Notes |
|---|---|
| Server, VM, privileged LXC | Works with the packages above, on Debian `apt install bubblewrap xvfb`. |
| Unprivileged LXC | Needs the option Nesting (`features: nesting=1` in Proxmox) for user namespaces. |
| Docker | The default seccomp and AppArmor profiles block user namespaces and mounts. The container needs `--security-opt seccomp=unconfined` and on hosts with AppArmor `--security-opt apparmor=unconfined`, or own profiles that allow them. Without systemd in the container limits are not possible. |

## Client

| Component | Requirement |
|---|---|
| Operating system | Linux on x86_64, Wayland or X11 |
| Disk space | A storage folder with room for the installed games |
| gamescope | For the in game overlay and for hosting Remote Play |
| GStreamer and PipeWire | For screen sharing and Remote Play |
| polkit (`pkexec`) | When joining a lobby for the first time, to create the virtual network device `fream0` and allow virtual controllers |

> **Note**
>
> Do not start the client with `sudo`. The desktop portal is not available then and created files belong to root.
## Network

- Clients connect to the server over HTTP or HTTPS. For access over the internet a reverse proxy with HTTPS is recommended.
- Multiplayer and Remote Play use direct UDP connections between clients. STUN servers determine the public address, and the server relays traffic when no direct connection is possible.
- A reverse proxy must pass WebSockets under `/api/ws/signaling` and must not buffer Server Sent Events.

<!-- page nav -->

---

[‹ Quick Start](../quick-start.md) · [Contents](../README.md) · [Server on Linux ›](server-linux.md) · [Deutsch](../../de/installation/requirements.md)
