#!/usr/bin/env python3
"""
Extracts every REST endpoint of fream-server from the controller sources, run by build.py

Writes tools/api/endpoints.generated.json with method, path, parameters, body type, return type, required right
and the Javadoc of the handler
The texts of the API reference in tools/api/endpoints.txt are matched by "METHOD path"
"""
import json
import os
import re

from sources import BACKEND, ROOT, WORKSPACE
SRC = os.path.join(BACKEND, 'fream-server', 'src', 'main', 'java')
OUT = os.path.join(ROOT, 'tools', 'api', 'endpoints.generated.json')
MAPPING = re.compile(r'@(Get|Post|Put|Delete|Patch|Request)Mapping\s*(\((.*?)\))?\s*$', re.S)


def mapping_paths(args):
    """
    Helper Method: Paths of a mapping annotation

    Args:
        args: str text between the parentheses of the annotation, may be None

    Returns:
        list of str paths, one empty path without any
    """
    if not args:
        return ['']
    m = re.search(r'(?:value|path)\s*=\s*(\{[^}]*\}|"[^"]*")', args)
    raw = m.group(1) if m else args
    paths = re.findall(r'"([^"]*)"', raw.split('method')[0] if not m else raw)
    return paths or ['']


def request_methods(args):
    """
    Helper Method: HTTP methods of a @RequestMapping

    Args:
        args: str text between the parentheses of the annotation, may be None

    Returns:
        list of str method names, e.g. GET
    """
    return re.findall(r'RequestMethod\.(\w+)', args or '')


def split_params(params):
    """
    Helper Method: Splits a parameter list at the commas outside of generics and parentheses

    Args:
        params: str parameter list of a method

    Returns:
        list of str parameters
    """
    depth, cur, out = 0, '', []
    for ch in params:
        if ch in '<(':
            depth += 1
        elif ch in '>)':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur)
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return [p.strip() for p in out]


def parse_param(p):
    """
    Helper Method: One handler parameter as request parameter

    Args:
        p: str parameter with its annotations

    Returns:
        dict with in, name, type, required and default, None for parameters that are no part of the request
    """
    ann = re.findall(r'@(\w+)(\(([^)]*)\))?', p)
    rest = re.sub(r'@\w+(\([^)]*\))?\s*', '', p).replace('final ', '').strip()
    parts = rest.rsplit(' ', 1)
    typ, name = (parts[0], parts[1]) if len(parts) == 2 else (rest, rest)
    for a, _, args in ann:
        if a in ('PathVariable', 'RequestParam', 'RequestHeader', 'RequestPart', 'RequestBody', 'CookieValue'):
            n = re.search(r'(?:name|value)\s*=\s*"([^"]+)"', args or '') or re.match(r'\s*"([^"]+)"', args or '')
            required = not re.search(r'required\s*=\s*false', args or '') and 'defaultValue' not in (args or '')
            default = re.search(r'defaultValue\s*=\s*"([^"]*)"', args or '')
            kind = {'PathVariable': 'path', 'RequestParam': 'query', 'RequestHeader': 'header', 'RequestPart': 'part',
                    'RequestBody': 'body', 'CookieValue': 'cookie'}[a]
            if typ.startswith('Optional<'):
                required = False
            return {'in': kind, 'name': n.group(1) if n else name, 'type': typ, 'required': required,
                    'default': default.group(1) if default else None}
    if typ in ('MultipartFile',):
        return {'in': 'part', 'name': name, 'type': typ, 'required': True, 'default': None}
    return None


def javadoc_before(src, pos):
    """
    Helper Method: Javadoc in front of a method, its annotations skipped

    Args:
        src: str source of the file
        pos: int start of the method

    Returns:
        str text of the Javadoc on one line, empty without one
    """
    chunk = src[:pos]
    m = re.search(r'/\*\*((?:(?!\*/).)*)\*/\s*((?:@[\w.]+(?:\((?:[^()]|\([^()]*\))*\))?\s*)*)$', chunk, re.S)
    if not m:
        return ''
    text = re.sub(r'^\s*\*\s?', '', m.group(1), flags=re.M).strip()
    text = re.sub(r'\{@(?:code|link) ([^}]*)\}', r'`\1`', text)
    return re.sub(r'\s+', ' ', text)


def core_permissions():
    """
    Helper Method: Constants of CorePermissions with their keys

    Returns:
        dict constant name to right key
    """
    src = open(os.path.join(SRC, 'org', 'fream', 'permission', 'CorePermissions.java'), encoding='utf-8').read()
    return dict(re.findall(r'public static final String (\w+) = "([^"]+)";', src))


def method_body(src, pos):
    """
    Helper Method: Body of a method from the first brace after pos

    Args:
        src: str source of the file
        pos: int position before the body

    Returns:
        str body with its braces
    """
    start = src.index('{', pos)
    depth, i = 0, start
    while i < len(src):
        depth += {'{': 1, '}': -1}.get(src[i], 0)
        i += 1
        if depth == 0:
            break
    return src[start:i]


def main():
    """
    Reads every controller and writes endpoints.generated.json
    """
    consts = core_permissions()
    endpoints = []
    for dirpath, _, files in os.walk(SRC):
        for f in sorted(files):
            if not f.endswith('.java'):
                continue
            path = os.path.join(dirpath, f)
            src = open(path, encoding='utf-8').read()
            if not re.search(r'@(Rest)?Controller\b', src):
                continue
            cls = re.search(r'\bclass\s+(\w+)', src)
            head = src[:cls.start()] if cls else ''
            base = ''
            bm = re.search(r'@RequestMapping\s*\(([^)]*)\)', head)
            if bm:
                base = mapping_paths(bm.group(1))[0]
            class_pre = re.search(r'@PreAuthorize\("([^"]+)"\)', head)
            class_perm = re.search(r'@RequiresPermission\("([^"]+)"\)', head)
            body = src[cls.end():] if cls else src
            offset = cls.end() if cls else 0
            for mm in re.finditer(r'((?:[ \t]*@[\w.]+(?:\((?:[^()]|\([^()]*\))*\))?\s*\n)+)[ \t]*public\s+([\w<>\[\], ?.]+?)\s+(\w+)\s*\(', body):
                annotations = mm.group(1)
                am = re.search(r'@(?:[a-z][\w]*\.)*(Get|Post|Put|Delete|Patch|Request)Mapping\b\s*(\(((?:[^()]|\([^()]*\))*)\))?', annotations)
                if not am:
                    continue
                kind = am.group(1)
                args = am.group(3)
                methods = [kind.upper()] if kind != 'Request' else (request_methods(args) or ['GET'])
                # parameters, balanced parentheses after the name
                start = offset + mm.end()
                depth, i = 1, start
                while depth and i < len(src):
                    depth += {'(': 1, ')': -1}.get(src[i], 0)
                    i += 1
                params = [parse_param(p) for p in split_params(src[start:i - 1])]
                params = [p for p in params if p]
                handler_body = method_body(src, i)
                checked = []
                for c in re.findall(r'CorePermissions\.(\w+)', annotations + handler_body):
                    key = consts.get(c)
                    if key and key not in checked:
                        checked.append(key)
                admin_only = bool(re.search(r'isAdmin\(', handler_body))
                pre = re.search(r'@PreAuthorize\("([^"]+)"\)', annotations)
                perm = re.search(r'@RequiresPermission\(\s*(?:value\s*=\s*)?"([^"]+)"', annotations)
                produces = re.search(r'produces\s*=\s*([^,)]+)', args or '')
                consumes = re.search(r'consumes\s*=\s*([^,)]+)', args or '')
                for p in mapping_paths(args):
                    for method in methods:
                        full = (base + p) or '/'
                        endpoints.append({
                            'method': method,
                            'path': full,
                            'handler': cls.group(1) + '.' + mm.group(3),
                            'file': os.path.relpath(path, WORKSPACE),
                            'returns': mm.group(2).strip(),
                            'params': params,
                            'auth': (pre.group(1) if pre else class_pre.group(1) if class_pre else None),
                            'permission': (perm.group(1) if perm else class_perm.group(1) if class_perm else None),
                            'rights': checked,
                            'adminCheck': admin_only,
                            'produces': produces.group(1).strip() if produces else None,
                            'consumes': consumes.group(1).strip() if consumes else None,
                            'javadoc': javadoc_before(src, offset + mm.start() + len(annotations) - len(annotations.lstrip())),
                        })
    endpoints.sort(key=lambda e: (e['path'], e['method']))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(endpoints, open(OUT, 'w'), indent=1)
    print('endpoints:', len(endpoints))


if __name__ == '__main__':
    main()
