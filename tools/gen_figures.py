#!/usr/bin/env python3
"""
Draws the overview figures of the documentation, architecture, flows and plugin levels, as SVG in the style of the
generated UML diagrams, run by build.py, edit the figures here, not in the SVG files

boxes: boxes with labels, optional group frames, arrows with labels
sequence: UML sequence diagram, participants and messages top to bottom
"""
import os
from html import escape

OUT = os.path.join(os.path.dirname(__file__), '..', 'diagrams')
FONT = 'Segoe UI, Roboto, Arial, sans-serif'
STROKE = '#8aa4c1'
FILL = '#eef3f9'
ACCENT_FILL = '#eef6ee'
ACCENT_STROKE = '#7aa37a'
TEXT = '#1f2328'
MUTED = '#59636e'


def svg(width, height, body):
    """
    Helper Method: SVG document with the arrow marker and a white background

    Args:
        width: int width
        height: int height
        body: str content

    Returns:
        str SVG
    """
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}">'
            '<defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>'
            f'<rect width="100%" height="100%" fill="#ffffff"/>{body}</svg>')


def text_lines(x, y, lines, size=13, weight=400, color=TEXT, anchor='middle'):
    """
    Helper Method: Lines of text below each other

    Args:
        x: float x
        y: float y of the first line
        lines: list of str lines
        size: float font size
        weight: int font weight
        color: str color
        anchor: str text anchor

    Returns:
        str SVG text elements
    """
    out = []
    for i, line in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i * (size + 4)}" font-size="{size}" font-weight="{weight}" fill="{color}" '
                   f'text-anchor="{anchor}">{escape(line)}</text>')
    return ''.join(out)


def boxes(name, width, height, items, arrows=(), groups=()):
    """
    Figure of boxes with arrows, written to diagrams/<name>.svg

    Args:
        name: str file name without extension
        width: int width
        height: int height
        items: dict id to x, y, w, h, title, sub lines and accent
        arrows: tuple of from, to, label, side of from, side of to and both ends
        groups: tuple of x, y, w, h and label of dashed frames
    """
    body = []
    for gx, gy, gw, gh, label in groups:
        body.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="10" fill="#fafbfc" stroke="#c9d3de" stroke-dasharray="5 4"/>')
        body.append(text_lines(gx + 12, gy + 20, [label], size=12, weight=600, color=MUTED, anchor='start'))
    pos = {}
    for key, (x, y, w, h, title, sub, accent) in items.items():
        pos[key] = (x, y, w, h)
        fill, stroke = (ACCENT_FILL, ACCENT_STROKE) if accent else (FILL, STROKE)
        body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
        top = y + h / 2 - (len(sub) * 16) / 2 + (4 if sub else 5)
        body.append(text_lines(x + w / 2, top, [title], size=14, weight=700))
        body.append(text_lines(x + w / 2, top + 19, sub, size=11.5, color=MUTED))

    def anchor_point(key, side):
        """
        Helper Method: Middle of one side of a box

        Args:
            key: str id of the box
            side: str top, bottom, left or right

        Returns:
            tuple x and y
        """
        x, y, w, h = pos[key]
        return {'top': (x + w / 2, y), 'bottom': (x + w / 2, y + h), 'left': (x, y + h / 2), 'right': (x + w, y + h / 2)}[side]

    for a in arrows:
        frm, to, label = a[0], a[1], a[2]
        sf = a[3] if len(a) > 3 else 'right'
        st = a[4] if len(a) > 4 else 'left'
        both = len(a) > 5 and a[5]
        x1, y1 = anchor_point(frm, sf)
        x2, y2 = anchor_point(to, st)
        start = ' marker-start="url(#a)"' if both else ''
        if sf in ('top', 'bottom') and st in ('top', 'bottom') and abs(x1 - x2) > 1:
            my = (y1 + y2) / 2
            body.append(f'<path d="M{x1},{y1} V{my} H{x2} V{y2}" fill="none" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#a)"{start}/>')
            lx, ly = (x1 + x2) / 2, my - 6
        elif sf in ('left', 'right') and st in ('left', 'right') and abs(y1 - y2) > 1:
            mx = (x1 + x2) / 2
            body.append(f'<path d="M{x1},{y1} H{mx} V{y2} H{x2}" fill="none" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#a)"{start}/>')
            lx, ly = mx + 6, (y1 + y2) / 2
        else:
            body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#a)"{start}/>')
            lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 7
        if label:
            anchor = 'start' if (sf in ('left', 'right') and st in ('left', 'right') and abs(y1 - y2) > 1) else 'middle'
            for i, line in enumerate(label.split('\n')):
                body.append(f'<text x="{lx}" y="{ly + i * 14}" font-size="11" fill="{MUTED}" text-anchor="{anchor}" '
                            f'paint-order="stroke" stroke="#ffffff" stroke-width="4">{escape(line)}</text>')
    write(name, svg(width, height, ''.join(body)))


def sequence(name, participants, messages, col=190, notes=()):
    """
    Sequence diagram, written to diagrams/<name>.svg

    Args:
        name: str file name without extension
        participants: list of str labels
        messages: list of from index, to index and label, a fourth true draws it dashed, or note, index and text
        col: int width of a column
        notes: unused
    """
    width = 40 + col * len(participants)
    top = 20
    height = top + 70 + 34 * len(messages) + 40
    body = []
    xs = [40 + col * i + col / 2 - 20 for i in range(len(participants))]
    for i, p in enumerate(participants):
        x = xs[i]
        w = col - 30
        body.append(f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="36" rx="6" fill="{FILL}" stroke="{STROKE}" stroke-width="1.3"/>')
        body.append(text_lines(x, top + 23, [p], size=13, weight=700))
        body.append(f'<line x1="{x}" y1="{top + 36}" x2="{x}" y2="{height - 16}" stroke="#c9d3de" stroke-dasharray="4 4"/>')
    y = top + 70
    for m in messages:
        if m[0] == 'note':
            _, i, text = m
            w = col * 1.6
            body.append(f'<rect x="{xs[i] - w / 2}" y="{y - 16}" width="{w}" height="24" rx="4" fill="#fff8e6" stroke="#e3c27a"/>')
            body.append(text_lines(xs[i], y + 1, [text], size=11.5, color=TEXT))
        else:
            a, b, label = m[:3]
            dashed = len(m) > 3 and m[3]
            dash = ' stroke-dasharray="6 4"' if dashed else ''
            if a == b:
                x = xs[a]
                body.append(f'<path d="M{x},{y - 6} h40 v14 h-40" fill="none" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#a)"/>')
                body.append(f'<text x="{x + 48}" y="{y + 4}" font-size="11.5" fill="{TEXT}">{escape(label)}</text>')
            else:
                x1, x2 = xs[a], xs[b]
                body.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MUTED}" stroke-width="1.3"{dash} marker-end="url(#a)"/>')
                body.append(f'<text x="{(x1 + x2) / 2}" y="{y - 6}" font-size="11.5" fill="{TEXT}" text-anchor="middle" '
                            f'paint-order="stroke" stroke="#ffffff" stroke-width="4">{escape(label)}</text>')
        y += 34
    write(name, svg(int(width), int(height), ''.join(body)))


def write(name, content):
    """
    Helper Method: Writes one figure

    Args:
        name: str file name without extension
        content: str SVG
    """
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(content)


def main():
    """
    Draws every figure
    """
    # Overall architecture
    boxes('overview-architecture', 980, 470, {
        'admin': (40, 40, 200, 70, 'Admin Panel', ['SvelteKit, served by', 'the server'], False),
        'client': (40, 190, 200, 90, 'Fream Client', ['Tauri: Rust + SvelteKit', 'Linux desktop'], False),
        'overlay': (40, 340, 200, 70, 'Game overlay', ['same binary, own process'], False),
        'server': (390, 120, 220, 170, 'Fream Server', ['Spring Boot', 'REST API, WebSocket', 'signaling', 'Plugins'], True),
        'db': (720, 60, 220, 60, 'Database', ['H2 file (data/)'], False),
        'media': (720, 150, 220, 60, 'Media and libraries', ['game folders, chunks, media'], False),
        'ext': (720, 240, 220, 60, 'External providers', ['metadata, GIFs, runtimes'], False),
        'game': (390, 340, 220, 70, 'Game', ['started by the client', 'through an executor'], False),
        'peer': (720, 340, 220, 70, 'Other clients', ['P2P: virtual LAN,', 'voice, Remote Play'], False),
    }, [
        ('admin', 'server', 'HTTPS / REST', 'right', 'left'),
        ('client', 'server', 'REST, downloads,\nsignaling', 'right', 'left'),
        ('server', 'db', '', 'right', 'left'),
        ('server', 'media', '', 'right', 'left'),
        ('server', 'ext', '', 'right', 'left'),
        ('client', 'game', 'starts', 'bottom', 'left'),
        ('overlay', 'client', 'Unix socket', 'top', 'bottom', True),
        ('game', 'peer', 'virtual LAN (P2P)', 'right', 'left'),
    ])

    # Request through the server
    boxes('overview-request-flow', 980, 230, {
        'req': (20, 80, 130, 70, 'Request', ['Bearer token'], False),
        'jwt': (190, 80, 150, 70, 'JWT filter', ['user exists?', 'locked?'], False),
        'perm': (380, 80, 170, 70, 'Permission check', ['@RequiresPermission', 'and in the code'], False),
        'ctrl': (590, 80, 150, 70, 'Controller', ['REST endpoint'], True),
        'svc': (780, 80, 170, 70, 'Service', ['via interface', 'from the plugin API'], False),
    }, [
        ('req', 'jwt', ''), ('jwt', 'perm', 'rights loaded'), ('perm', 'ctrl', 'allowed'), ('ctrl', 'svc', ''),
        ('jwt', 'jwt', ''),
    ])

    # Game start sequence
    sequence('sequence-game-start', ['User', 'Client UI', 'Client core', 'Server', 'Game'], [
        (0, 1, 'Play'),
        (1, 2, 'launch_game(gameId)'),
        (2, 3, 'executor and plan (sync)'),
        (3, 2, 'execution plan', True),
        (2, 2, 'check runtimes, prefix'),
        ('note', 2, 'runs ON_GAME_INSTALL once if needed'),
        (2, 2, 'replace placeholders'),
        (2, 4, 'ON_GAME_START: start command'),
        (2, 3, 'now playing'),
        (4, 2, 'game ends', True),
        (2, 2, 'ON_GAME_CLOSE, sync saves'),
        (2, 3, 'stopped playing, upload saves'),
    ], col=180)

    # Download
    sequence('sequence-download', ['Client', 'Server'], [
        (0, 1, 'GET manifest'),
        (1, 0, 'manifest.sha256', True),
        ('note', 0, 'several workers in parallel'),
        (0, 1, 'GET chunk n'),
        (1, 0, 'chunk bytes', True),
        (0, 0, 'check SHA256, retry on error'),
        (0, 0, 'unpack, ON_GAME_INSTALL'),
    ], col=260)

    # Rights resolution
    boxes('overview-permissions', 980, 300, {
        'core': (30, 40, 180, 60, 'Core rights', ['CorePermissions'], False),
        'plug': (30, 120, 180, 60, 'Plugin rights', ['plugin.<id>.*'], False),
        'content': (30, 200, 180, 60, 'Content rights', ['content.library / tag'], False),
        'roles': (290, 60, 200, 80, 'Roles', ['ALLOW / DENY, limits', 'by priority'], False),
        'personal': (290, 170, 200, 70, 'Personal', ['adjustments per user'], False),
        'eff': (570, 100, 180, 90, 'Effective rights', ['per request, cached', 'briefly'], True),
        'use': (820, 100, 140, 90, 'Checks', ['API, clients', 'hide UI'], False),
    }, [
        ('core', 'roles', ''), ('plug', 'roles', ''), ('content', 'personal', ''),
        ('roles', 'eff', ''), ('personal', 'eff', 'wins over roles'), ('eff', 'use', ''),
    ])

    # Plugin kinds and levels
    boxes('overview-plugin-kinds', 980, 360, {
        'server': (40, 60, 260, 110, 'Server plugin', ['Java code in the server', 'endpoints, providers,', 'settings, rights, data'], False),
        'both': (360, 60, 260, 110, 'Server and client', ['Java code plus', 'folder fream-client/'], True),
        'client': (680, 60, 260, 110, 'Client plugin', ['type=client, no Java code', 'only fream-client/'], False),
        'sandbox': (40, 245, 200, 75, 'sandbox', ['own isolated pages'], False),
        'theme': (275, 245, 200, 75, 'theme', ['plus CSS for the client'], False),
        'ui': (510, 245, 200, 75, 'ui', ['plus a module inside', 'the client'], False),
        'native': (745, 245, 195, 75, 'native', ['plus an own program', 'per platform'], False),
    }, [
        ('sandbox', 'theme', ''), ('theme', 'ui', ''), ('ui', 'native', ''),
    ], groups=[(20, 210, 940, 130, 'Levels of a client part, each one adds access to the previous')])

    # Plugin install lifecycle
    boxes('overview-plugin-lifecycle', 980, 260, {
        'up': (20, 30, 150, 70, 'Upload', ['or repository'], False),
        'stage': (210, 30, 150, 70, 'staging/', ['jar + .sig'], False),
        'start': (400, 30, 170, 70, 'Next start', ['checks signature,', 'requirements'], True),
        'inst': (610, 30, 160, 70, 'installed/<id>/', ['state.json'], False),
        'run': (810, 30, 150, 70, 'RUNNING', ['switch on / off'], False),
        'rej': (400, 160, 170, 70, 'Rejected', ['reason in the menu'], False),
        'acc': (610, 160, 160, 70, 'Admin accepts', ['unsigned jar'], False),
    }, [
        ('up', 'stage', ''), ('stage', 'start', 'restart'), ('start', 'inst', 'ok'), ('inst', 'run', ''),
        ('start', 'rej', 'problem', 'bottom', 'top'), ('rej', 'acc', 'if only unsigned'),
        ('acc', 'start', 'restart', 'top', 'bottom'),
    ])

    # Client plugin runtime
    boxes('overview-client-plugins', 980, 400, {
        'server': (30, 150, 170, 90, 'Server', ['GET /api/plugins', 'client.zip'], False),
        'cache': (250, 150, 180, 90, 'Plugin cache', ['per server, plugin,', 'version'], False),
        'frame': (500, 40, 200, 80, 'Sandbox frame', ['iframe, own origin', 'postMessage bridge'], False),
        'theme': (500, 150, 200, 80, 'Theme', ['CSS variables'], False),
        'ui': (500, 260, 200, 90, 'ui module', ['activate(fream)', 'docking points'], True),
        'native': (770, 260, 180, 90, 'Native program', ['JSON lines over', 'stdin / stdout'], False),
        'consent': (770, 40, 180, 80, 'Consent', ['per user and', 'version'], False),
    }, [
        ('server', 'cache', 'download once'), ('cache', 'frame', 'fream-plugin://', 'right', 'left'),
        ('cache', 'theme', '', 'right', 'left'), ('cache', 'ui', '', 'right', 'left'),
        ('ui', 'native', 'start, send'), ('consent', 'frame', 'needed before', 'left', 'right'),
    ])

    # Multiplayer
    boxes('overview-multiplayer', 980, 330, {
        'a': (40, 40, 230, 110, 'Client A', ['TAP fream0', '10.77.12.1', 'game A'], False),
        'b': (710, 40, 230, 110, 'Client B', ['TAP fream0', '10.77.12.2', 'game B'], False),
        'srv': (375, 200, 230, 100, 'Server', ['lobby, addresses,', 'signaling WebSocket,', 'relay if needed'], True),
    }, [
        ('a', 'b', 'Ethernet frames over UDP (P2P)', 'right', 'left', True),
        ('a', 'srv', 'join, signaling', 'bottom', 'left'),
        ('b', 'srv', 'join, signaling', 'bottom', 'right'),
    ])

    # Game bridge
    sequence('sequence-game-invite', ['Game A', 'Emulator A', 'Client A', 'Client B', 'Emulator B'], [
        (0, 1, 'invite friends'),
        (1, 2, 'invite_dialog {join_token}'),
        (2, 2, 'window with lobby members'),
        (2, 3, 'chat invite'),
        (3, 3, 'user accepts, starts game'),
        (3, 4, 'join {join_token}'),
        (4, 4, 'game joins the session'),
    ], col=190)


if __name__ == '__main__':
    main()
    print('figures written')
