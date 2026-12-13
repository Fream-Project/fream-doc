#!/usr/bin/env python3
"""
Generates the UML class diagrams of the documentation from the code, run by build.py, never edit the SVGs by hand

Backend: one diagram per Java package, fream-plugin-api and fream-server together, API types are marked <<API>>
Client: one diagram per frontend folder and per Rust module of src-tauri
Writes diagrams/backend-<package>.svg, client-<area>.svg and diagrams/index.json with what exists
"""
import json
import os
import re
import sys
from html import escape

from sources import BACKEND, CLIENT, ROOT
OUT = os.path.join(ROOT, 'diagrams')
JAVA_ROOTS = [
    ('api', os.path.join(BACKEND, 'fream-plugin-api', 'src', 'main', 'java')),
    ('server', os.path.join(BACKEND, 'fream-server', 'src', 'main', 'java')),
]
BASE_PACKAGE = 'org.fream'

# width of one character, 12px monospace
CHAR_W = 7.0
LINE_H = 16
PAD = 8
MAX_MEMBERS = 9
MAX_LINE = 52
GAP_X = 40
GAP_Y = 46


def strip_comments(src):
    """
    Helper Method: Java source without comments and with empty string literals

    Args:
        src: str source

    Returns:
        str source to search in
    """
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    src = re.sub(r'//[^\n]*', '', src)
    src = re.sub(r'"(?:\\.|[^"\\])*"', '""', src)
    return src


def simplify_type(t):
    """
    Helper Method: Type without package prefixes and extra spaces

    Args:
        t: str type as written

    Returns:
        str short type
    """
    t = re.sub(r'\b[a-z][\w]*\.(?=[a-zA-Z])', '', t)  # drop package prefixes
    t = re.sub(r'\s+', ' ', t).strip()
    return t


def split_params(params):
    """
    Helper Method: Splits a parameter list at the commas outside of generics

    Args:
        params: str parameter list

    Returns:
        list of str parameters
    """
    depth, cur, out = 0, '', []
    for ch in params:
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur)
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return [p.strip() for p in out if p.strip()]


def param_types(params):
    """
    Helper Method: Types of a parameter list, annotations and names left out

    Args:
        params: str parameter list

    Returns:
        list of str short types
    """
    types = []
    for p in split_params(params):
        p = re.sub(r'@\w+(\([^)]*\))?\s*', '', p).replace('final ', '').strip()
        parts = p.rsplit(' ', 1)
        types.append(simplify_type(parts[0]) if len(parts) == 2 else simplify_type(p))
    return types


def top_level_body(src, start):
    """
    Helper Method: Class body at depth 1 only, members of nested classes and method bodies removed

    Args:
        src: str source without comments
        start: int position of the opening brace of the class

    Returns:
        str top level of the body
    """
    depth, out = 0, []
    for ch in src[start:]:
        if ch == '{':
            depth += 1
            if depth == 1:
                continue
            if depth == 2:
                # the opening brace of a method stays visible to the member patterns
                out.append('{')
                continue
        elif ch == '}':
            depth -= 1
            if depth == 0:
                break
        if depth == 1:
            out.append(ch)
        elif depth == 2 and ch == '{':
            pass
    return ''.join(out)


def parse_java(path, origin):
    """
    Helper Method: Name, kind, stereotypes, fields, public methods and relations of a Java type

    Args:
        path: str Java file
        origin: str api or server

    Returns:
        dict class for the diagram, None without a type
    """
    src = strip_comments(open(path, encoding='utf-8').read())
    m = re.search(r'^\s*((?:@\w+(?:\([^)]*\))?\s*)*)(public\s+|protected\s+)?((?:abstract|final|sealed|static|non-sealed)\s+)*'
                  r'(class|interface|record|enum|@interface)\s+(\w+)(<[^{]*?>)?\s*(\([^)]*\))?\s*'
                  r'(extends\s+[^{]+?)?\s*(implements\s+[^{]+?)?\s*(permits\s+[^{]+?)?\{', src, flags=re.M)
    if not m:
        return None
    annotations = m.group(1) or ''
    kind = m.group(4)
    name = m.group(5)
    abstract = 'abstract' in (m.group(3) or '')
    record_params = m.group(7)
    extends = [simplify_type(x) for x in split_params(m.group(8)[7:])] if m.group(8) else []
    implements = [simplify_type(x) for x in split_params(m.group(9)[10:])] if m.group(9) else []
    body = top_level_body(src, m.end() - 1)

    fields, methods, deps = [], [], set()
    if record_params:
        for p in split_params(record_params[1:-1]):
            p = re.sub(r'@\w+(\([^)]*\))?\s*', '', p).strip()
            parts = p.rsplit(' ', 1)
            if len(parts) == 2:
                fields.append(parts[1] + ': ' + simplify_type(parts[0]))
                deps.add(simplify_type(parts[0]))
    if kind == 'enum':
        consts = re.match(r'\s*([A-Z0-9_,\s]+(?:\([^;]*?\))?[A-Z0-9_,\s(),"\w.:-]*?)(;|$)', body)
        names = re.findall(r'\b([A-Z][A-Z0-9_]+)\b(?:\s*\(|\s*,|\s*;|\s*$)', body.split(';')[0])
        fields.extend(names[:MAX_MEMBERS])

    # fields, instance and constant, on the top level of the body
    for fm in re.finditer(r'(?:^|;|\})\s*((?:@\w+(?:\([^)]*\))?\s*)*)((?:public|protected|private)\s+)?((?:static|final|transient|volatile)\s+)*'
                          r'([\w.<>\[\], ?]+?)\s+(\w+)\s*(=[^;]*)?;', body):
        typ, fname = fm.group(4).strip(), fm.group(5)
        if typ in ('return', 'throw', 'new', 'else') or '(' in typ:
            continue
        vis = (fm.group(2) or '').strip()
        mods = fm.group(3) or ''
        prefix = {'public': '+', 'protected': '#', 'private': '-'}.get(vis, '~')
        static = 'static' in mods
        if static and 'final' in mods and fname.isupper():
            fields.append(prefix + fname)
        elif not static:
            fields.append(prefix + fname + ': ' + simplify_type(typ))
            deps.add(simplify_type(typ))
    # methods and constructors
    for mm in re.finditer(r'(?m)^[ \t]*((?:@\w+(?:\([^)]*\))?\s*)*)((?:public|protected|private)\s+)?((?:static|final|abstract|default|synchronized)\s+)*'
                          r'(<[^>]+>\s+)?([\w.<>\[\], ?]+?\s+)?(\w+)\s*\(([^)]*)\)\s*(throws [\w., ]+)?\s*[{;]', body):
        mname = mm.group(6)
        if mname in ('if', 'for', 'while', 'switch', 'catch', 'return', 'synchronized', 'new'):
            continue
        ret = (mm.group(5) or '').strip()
        vis = (mm.group(2) or '').strip()
        if kind == 'interface' and not vis:
            vis = 'public'
        if vis != 'public' and not (kind in ('class', 'enum') and vis == 'protected'):
            continue
        ptypes = param_types(mm.group(7))
        if mname == name and not ret:
            deps.update(ptypes)
            # constructor, only its dependencies
            continue
        if not ret or ret in ('record', 'class', 'interface', 'enum', 'new', 'return'):
            continue
        sig = ('+' if vis == 'public' else '#') + mname + '(' + ', '.join(ptypes) + ')' + ('' if ret == 'void' else ': ' + simplify_type(ret))
        methods.append(sig)

    stereo = []
    if origin == 'api':
        stereo.append('API')
    for a in ('RestController', 'Service', 'Component', 'Entity', 'Configuration', 'Embeddable'):
        if re.search(r'@' + a + r'\b', annotations):
            stereo.append(a)
    if kind == 'interface':
        stereo.insert(0, 'interface')
    elif kind == 'record':
        stereo.insert(0, 'record')
    elif kind == 'enum':
        stereo.insert(0, 'enum')
    elif kind == '@interface':
        stereo.insert(0, 'annotation')
    elif abstract:
        stereo.insert(0, 'abstract')
    return {
        'name': name, 'kind': kind, 'stereo': stereo, 'fields': fields, 'methods': methods,
        'extends': extends, 'implements': implements, 'deps': deps,
    }


def java_packages():
    """
    Helper Method: All types of plugin API and server by package

    Returns:
        dict package name to list of classes
    """
    packages = {}
    for origin, root in JAVA_ROOTS:
        base = os.path.join(root, *BASE_PACKAGE.split('.'))
        for dirpath, _, files in os.walk(base):
            rel = os.path.relpath(dirpath, base).replace(os.sep, '.')
            pkg = BASE_PACKAGE if rel == '.' else BASE_PACKAGE + '.' + rel
            for f in sorted(files):
                if f.endswith('.java') and f != 'package-info.java':
                    c = parse_java(os.path.join(dirpath, f), origin)
                    if c:
                        packages.setdefault(pkg, []).append(c)
    return packages


def clip(s):
    """
    Helper Method: Line cut to the box width

    Args:
        s: str line

    Returns:
        str line of at most MAX_LINE characters
    """
    return s if len(s) <= MAX_LINE else s[:MAX_LINE - 3] + '...'


def box_lines(c):
    """
    Helper Method: Field and method lines of a box, cut after MAX_MEMBERS

    Args:
        c: dict class

    Returns:
        tuple of field lines and method lines
    """
    fields = [clip(f) for f in c['fields'][:MAX_MEMBERS]]
    if len(c['fields']) > MAX_MEMBERS:
        fields.append('... ' + str(len(c['fields']) - MAX_MEMBERS) + ' more')
    methods = [clip(m) for m in c['methods'][:MAX_MEMBERS]]
    if len(c['methods']) > MAX_MEMBERS:
        methods.append('... ' + str(len(c['methods']) - MAX_MEMBERS) + ' more')
    return fields, methods


def measure(c):
    """
    Helper Method: Size and content of a box

    Args:
        c: dict class

    Returns:
        tuple of width, height, head height, field lines, method lines and stereotype text
    """
    fields, methods = box_lines(c)
    stereo = '<<' + ', '.join(c['stereo']) + '>>' if c['stereo'] else ''
    width = max([len(c['name']) * 8.0, len(stereo) * 6.2] + [len(x) * CHAR_W for x in fields + methods] + [120]) + 2 * PAD
    head = (LINE_H if stereo else 0) + LINE_H + PAD
    height = head + PAD + max(1, len(fields)) * LINE_H + PAD + max(1, len(methods)) * LINE_H + PAD
    return width, height, head, fields, methods, stereo


def layout(classes):
    """
    Helper Method: Places the boxes in rows, interfaces and abstract types first, then records and enums, then the
    rest, each row about 1200px wide

    Args:
        classes: list of classes

    Returns:
        tuple of positions by name, total width and total height
    """
    order = sorted(classes, key=lambda c: (
        0 if 'interface' in c['stereo'] or 'abstract' in c['stereo'] else 1 if c['kind'] in ('record', 'enum', '@interface') else 2,
        c['name']))
    max_row = 1250
    rows, row, row_w = [], [], 0
    for c in order:
        w = measure(c)[0]
        if row and row_w + w > max_row:
            rows.append(row)
            row, row_w = [], 0
        row.append(c)
        row_w += w + GAP_X
    if row:
        rows.append(row)
    pos = {}
    y = 20
    total_w = 0
    for r in rows:
        x = 20
        h_max = 0
        for c in r:
            w, h = measure(c)[:2]
            pos[c['name']] = (x, y, w, h)
            x += w + GAP_X
            h_max = max(h_max, h)
        total_w = max(total_w, x)
        y += h_max + GAP_Y
    return pos, total_w, y


def edge_point(box, tx, ty):
    """
    Helper Method: Point on the border of a box towards a target

    Args:
        box: tuple x, y, width, height
        tx: float x of the target
        ty: float y of the target

    Returns:
        tuple x and y
    """
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    sx = (w / 2) / abs(dx) if dx else float('inf')
    sy = (h / 2) / abs(dy) if dy else float('inf')
    s = min(sx, sy)
    return cx + dx * s, cy + dy * s


def svg_for(title, classes, relations):
    """
    Helper Method: SVG of one diagram, relations below the boxes

    Args:
        title: str title above the diagram
        classes: list of classes or modules
        relations: list of tuples kind, from, to

    Returns:
        str SVG
    """
    pos, width, height = layout(classes)
    parts = []
    title_h = 28
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(width) + 20}" height="{int(height) + title_h}" '
                 f'viewBox="0 0 {int(width) + 20} {int(height) + title_h}" font-family="Segoe UI, Roboto, Arial, sans-serif">')
    parts.append('<defs>'
                 '<marker id="tri" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="11" markerHeight="11" orient="auto-start-reverse">'
                 '<path d="M0,0 L10,5 L0,10 z" fill="#ffffff" stroke="#4a6a8a"/></marker>'
                 '<marker id="open" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
                 '<path d="M0,0 L10,5 L0,10" fill="none" stroke="#9aa7b4"/></marker></defs>')
    parts.append('<rect width="100%" height="100%" fill="#ffffff"/>')
    parts.append(f'<text x="20" y="20" font-size="14" font-weight="700" fill="#1f2328">{escape(title)}</text>')
    parts.append(f'<g transform="translate(0,{title_h - 10})">')
    # relations below the boxes
    for kind, a, b in relations:
        if a not in pos or b not in pos or a == b:
            continue
        ba, bb = pos[a], pos[b]
        x1, y1 = edge_point(ba, bb[0] + bb[2] / 2, bb[1] + bb[3] / 2)
        x2, y2 = edge_point(bb, ba[0] + ba[2] / 2, ba[1] + ba[3] / 2)
        if kind == 'extends':
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4a6a8a" stroke-width="1.3" marker-end="url(#tri)"/>')
        elif kind == 'implements':
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4a6a8a" stroke-width="1.3" stroke-dasharray="6 4" marker-end="url(#tri)"/>')
        else:
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#b4bec8" stroke-width="1" marker-end="url(#open)"/>')
    for c in classes:
        x, y, w, h = pos[c['name']]
        _, _, head, fields, methods, stereo = measure(c)
        api = 'API' in c['stereo']
        fill = '#eef6ee' if api else '#eef3f9'
        stroke = '#7aa37a' if api else '#8aa4c1'
        parts.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="#ffffff" stroke="{stroke}" stroke-width="1.2"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{head:.0f}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        ty = y + LINE_H
        if stereo:
            parts.append(f'<text x="{x + w / 2:.1f}" y="{ty - 2}" font-size="10.5" fill="#59636e" text-anchor="middle">{escape(stereo)}</text>')
            ty += LINE_H
        italic = ' font-style="italic"' if ('interface' in c['stereo'] or 'abstract' in c['stereo']) else ''
        parts.append(f'<text x="{x + w / 2:.1f}" y="{ty}" font-size="13" font-weight="700" fill="#1f2328" text-anchor="middle"{italic}>{escape(c["name"])}</text>')
        fy = y + head + PAD + LINE_H - 4
        for f in fields:
            parts.append(f'<text x="{x + PAD}" y="{fy}" font-size="11.5" font-family="Consolas, Menlo, monospace" fill="#24292f">{escape(f)}</text>')
            fy += LINE_H
        sep = y + head + PAD + max(1, len(fields)) * LINE_H + PAD / 2
        parts.append(f'<line x1="{x}" y1="{sep:.1f}" x2="{x + w:.0f}" y2="{sep:.1f}" stroke="{stroke}" stroke-width="1"/>')
        my = sep + PAD / 2 + LINE_H - 2
        for m in methods:
            parts.append(f'<text x="{x + PAD}" y="{my:.1f}" font-size="11.5" font-family="Consolas, Menlo, monospace" fill="#24292f">{escape(m)}</text>')
            my += LINE_H
    parts.append('</g></svg>')
    return '\n'.join(parts)


def relations_for(classes, all_names_in_package):
    """
    Helper Method: extends, implements and uses between the types of one package

    Args:
        classes: list of classes
        all_names_in_package: unused

    Returns:
        list of tuples kind, from, to
    """
    rel = []
    names = {c['name'] for c in classes}
    for c in classes:
        for e in c['extends']:
            base = re.sub(r'<.*', '', e)
            if base in names:
                rel.append(('extends' if c['kind'] != 'interface' else 'extends', c['name'], base))
        for i in c['implements']:
            base = re.sub(r'<.*', '', i)
            if base in names:
                rel.append(('implements', c['name'], base))
        linked = {r[2] for r in rel if r[1] == c['name']}
        for d in sorted(c['deps']):
            for n in re.findall(r'\b([A-Z]\w+)\b', d):
                if n in names and n != c['name'] and n not in linked:
                    rel.append(('uses', c['name'], n))
                    linked.add(n)
    return rel


def ts_module(path, rel):
    """
    Helper Method: Exports, props and imports of a TypeScript or Svelte file

    Args:
        path: str file
        rel: str path shown in the diagram

    Returns:
        dict module for the diagram
    """
    src = open(path, encoding='utf-8').read()
    name = os.path.basename(path)
    exports, props, imports = [], [], set()
    code = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    code = re.sub(r'(?m)^\s*//.*$', '', code)
    for m in re.finditer(r'export\s+(async\s+)?function\s+(\w+)\s*(<[^>]*>)?\s*\(([^)]*)\)', code):
        params = [re.split(r'[?:=]', p.strip())[0].strip() for p in split_params(m.group(4))]
        exports.append('+' + m.group(2) + '(' + ', '.join(p for p in params if p) + ')')
    for m in re.finditer(r'export\s+const\s+(\w+)', code):
        exports.append('+' + m.group(1))
    for m in re.finditer(r'export\s+(interface|type|class|enum)\s+(\w+)', code):
        exports.append('+' + m.group(2) + ' <' + m.group(1) + '>')
    if name.endswith('.svelte'):
        pm = re.search(r'let\s*\{([^}]*)\}\s*(?::[^=]*)?=\s*\$props\(\)', code, flags=re.S)
        if pm:
            for p in split_params(pm.group(1)):
                p = p.split('=')[0].split(':')[0].strip()
                if p and re.match(r'^\w+$', p):
                    props.append('prop ' + p)
        for m in re.finditer(r'export\s+let\s+(\w+)', code):
            props.append('prop ' + m.group(1))
    for m in re.finditer(r'''import\s+(?:[^'"]+?\s+from\s+)?['"]([^'"]+)['"]''', code):
        imports.add(m.group(1))
    kind = 'component' if name.endswith('.svelte') else 'module'
    return {
        'name': name, 'kind': kind, 'stereo': [kind], 'fields': props, 'methods': exports,
        'extends': [], 'implements': [], 'deps': set(), 'imports': imports, 'path': rel,
    }


def rust_module(path, rel):
    """
    Helper Method: Public functions, Tauri commands, types and uses of a Rust file, tests left out

    Args:
        path: str file
        rel: str path shown in the diagram

    Returns:
        dict module for the diagram
    """
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'(?s)#\[cfg\(test\)\].*', '', src)
    name = os.path.basename(path)
    items, types = [], []
    for m in re.finditer(r'(#\[tauri::command\]\s*)?pub(?:\(crate\))?\s+(async\s+)?fn\s+(\w+)\s*(<[^>]*>)?\s*\(([^)]*)\)', src, flags=re.S):
        params = []
        for p in split_params(m.group(5)):
            pn = p.split(':')[0].strip().replace('mut ', '')
            if pn and pn not in ('&self', 'self', '&mut self') and not pn.startswith('_'):
                params.append(pn)
        items.append(('cmd ' if m.group(1) else '+') + m.group(3) + '(' + ', '.join(params) + ')')
    for m in re.finditer(r'pub(?:\(crate\))?\s+(struct|enum|trait)\s+(\w+)', src):
        types.append(m.group(2) + ' <' + m.group(1) + '>')
    uses = set(re.findall(r'(?:super|crate::\w+)::(\w+)', src))
    return {
        'name': name, 'kind': 'module', 'stereo': ['rust'], 'fields': types, 'methods': items,
        'extends': [], 'implements': [], 'deps': set(), 'imports': uses, 'path': rel,
    }


def client_groups():
    """
    Helper Method: Modules of the client by group, one group per frontend folder and per Rust module

    Returns:
        dict group key to list of modules
    """
    groups = {}
    src = os.path.join(CLIENT, 'src')
    lib = os.path.join(src, 'lib')
    simple = {
        'lib-core': [os.path.join(lib, f) for f in sorted(os.listdir(lib)) if f.endswith('.ts')],
    }
    for sub in ('api', 'plugins', 'stores', 'stream', 'tauri', 'utils'):
        d = os.path.join(lib, sub)
        if os.path.isdir(d):
            simple['lib-' + sub] = [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(('.ts', '.svelte'))]
    comp = os.path.join(lib, 'components')
    for dirpath, _, files in os.walk(comp):
        rel = os.path.relpath(dirpath, comp)
        key = 'components' if rel == '.' else 'components-' + rel.replace(os.sep, '-')
        simple[key] = [os.path.join(dirpath, f) for f in sorted(files) if f.endswith(('.svelte', '.ts'))]
    routes = os.path.join(src, 'routes')
    route_files = []
    for dirpath, _, files in os.walk(routes):
        for f in sorted(files):
            if f.endswith(('.svelte', '.ts')):
                route_files.append(os.path.join(dirpath, f))
    simple['routes'] = route_files
    for key, files in simple.items():
        mods = []
        for f in files:
            m = ts_module(f, os.path.relpath(f, CLIENT))
            if key == 'routes':
                m['name'] = os.path.relpath(f, routes).replace(os.sep, '/')
            mods.append(m)
        if mods:
            groups['client-' + key] = mods
    rs = os.path.join(CLIENT, 'src-tauri', 'src')
    top = [rust_module(os.path.join(rs, f), 'src-tauri/src/' + f) for f in sorted(os.listdir(rs)) if f.endswith('.rs')]
    groups['client-rust-root'] = top
    for d in sorted(os.listdir(rs)):
        dp = os.path.join(rs, d)
        if os.path.isdir(dp):
            mods = []
            for dirpath, _, files in os.walk(dp):
                for f in sorted(files):
                    if f.endswith('.rs'):
                        m = rust_module(os.path.join(dirpath, f), os.path.relpath(os.path.join(dirpath, f), CLIENT))
                        m['name'] = os.path.relpath(os.path.join(dirpath, f), dp).replace(os.sep, '/')
                        mods.append(m)
            if mods:
                groups['client-rust-' + d] = mods
    return groups


def client_relations(mods):
    """
    Helper Method: Imports between the modules of one group

    Args:
        mods: list of modules

    Returns:
        list of tuples uses, from, to
    """
    rel = []
    by_stem = {}
    for m in mods:
        stem = re.sub(r'\.(ts|svelte|rs)$', '', os.path.basename(m['name']))
        by_stem.setdefault(stem, m['name'])
    for m in mods:
        for imp in sorted(m['imports']):
            stem = re.sub(r'\.(ts|svelte|svelte\.ts|rs)$', '', imp.split('/')[-1])
            target = by_stem.get(stem)
            if target and target != m['name']:
                rel.append(('uses', m['name'], target))
    return rel


def main():
    """
    Writes all diagrams and diagrams/index.json, old diagrams are removed first
    """
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if (f.startswith('backend-') or f.startswith('client-')) and f.endswith('.svg'):
            os.remove(os.path.join(OUT, f))
    index = {'backend': [], 'client': []}
    for pkg, classes in sorted(java_packages().items()):
        short = pkg[len(BASE_PACKAGE):].lstrip('.') or 'root'
        file = 'backend-' + short.replace('.', '-') + '.svg'
        svg = svg_for('Package ' + pkg, classes, relations_for(classes, None))
        open(os.path.join(OUT, file), 'w', encoding='utf-8').write(svg)
        index['backend'].append({'package': pkg, 'file': file, 'classes': sorted(c['name'] for c in classes)})
    for key, mods in sorted(client_groups().items()):
        file = key + '.svg'
        title = key.replace('client-', 'Client: ').replace('-', '/')
        svg = svg_for(title, mods, client_relations(mods))
        open(os.path.join(OUT, file), 'w', encoding='utf-8').write(svg)
        index['client'].append({'group': key, 'file': file, 'modules': [m['name'] for m in mods]})
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
    print('backend diagrams:', len(index['backend']), 'client diagrams:', len(index['client']))


if __name__ == '__main__':
    sys.exit(main())
