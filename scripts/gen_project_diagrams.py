#!/usr/bin/env python3
"""Generate simple dark architecture diagrams (no methods) for each portfolio project."""
from pathlib import Path
from xml.sax.saxutils import escape

W, H = 800, 440
VY, VH = 40, 400  # visible band (top 40px is empty margin)
BG = '#0e1218'
FILL = '#1f242c'
STROKE = '#5d636d'
SEP = '#363c46'
TEXT = '#f3f4f6'
LINE = '#c8ccd2'
LABEL = '#aab0ba'
FONT = "'Helvetica Neue', Helvetica, Arial, 'Liberation Sans', sans-serif"
CW = 0.57  # average char width factor


class Node:
    def __init__(self, nid, label, x, cy, w, h=None, dashed=False):
        self.id = nid
        self.lines = label.split('\n')
        self.x, self.cy, self.w = x, cy, w
        base = 12 + 15 * len(self.lines)
        self.head = base
        self.h = h if h else base + 8
        if h and h < base + 8:
            self.h = base + 8
        self.dashed = dashed

    @property
    def y(self):
        return self.cy - self.h / 2

    @property
    def r(self):
        return self.x + self.w

    @property
    def b(self):
        return self.y + self.h

    @property
    def cx(self):
        return self.x + self.w / 2


def fit_font(lines, w, maxfs=15):
    longest = max(len(s) for s in lines)
    return max(9.5, min(maxfs, (w - 14) / (longest * CW)))


def render(spec, out):
    nodes = {n.id: n for n in spec['nodes']}
    edges = spec['edges']
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {VY} {W} {VH}" width="{W}" height="{VH}" font-family="{FONT}">')
    svg.append(f'<title>{escape(spec["title"])}</title>')
    svg.append('''<defs>
<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="%s" stroke-width="1.5"/></marker>
<marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1 L11 6 L1 11 Z" fill="%s" stroke="%s" stroke-width="1.3"/></marker>
<marker id="dia" viewBox="0 0 14 10" refX="1" refY="5" markerWidth="14" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 5 L7 1 L13 5 L7 9 Z" fill="%s" stroke="%s" stroke-width="1.3"/></marker>
</defs>''' % (LINE, BG, LINE, BG, LINE))
    svg.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')

    # groups (dashed containers)
    for g in spec.get('groups', []):
        ns = [nodes[i] for i in g['ids']]
        x0 = min(n.x for n in ns) - 14
        x1 = max(n.r for n in ns) + 14
        y0 = min(n.y for n in ns) - 30
        y1 = max(n.b for n in ns) + 14
        svg.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="8" fill="none" stroke="{SEP}" stroke-width="1.4" stroke-dasharray="6 5"/>')
        svg.append(f'<text x="{x0+12}" y="{y0+19}" font-size="12" fill="{LABEL}">{escape(g["label"])}</text>')

    # ---- edge routing -------------------------------------------------
    info = []
    for e in edges:
        s, d = nodes[e['from']], nodes[e['to']]
        info.append(dict(e=e, s=s, d=d))

    def spread(items, node, side):
        """Assign attachment y positions on a left/right node side."""
        items.sort(key=lambda it: it['other_cy'])
        n = len(items)
        if n == 1:
            items[0][side] = node.cy
            return
        span = max(0, node.h / 2 - 11)
        for i, it in enumerate(items):
            it[side] = node.cy - span + (2 * span) * i / (n - 1)

    # collect attachment groups
    groups = {}
    for it in info:
        e, s, d = it['e'], it['s'], it['d']
        if 'pts' in e or abs(s.x - d.x) < 5:
            it['mode'] = 'pts' if 'pts' in e else 'vert'
            continue
        it['mode'] = 'h'
        rightward = d.x > s.x
        it['rightward'] = rightward
        it['sside'] = 'r' if rightward else 'l'
        it['dside'] = 'l' if rightward else 'r'
        groups.setdefault((s.id, it['sside'], 'out'), []).append(it)
        groups.setdefault((d.id, it['dside'], 'in'), []).append(it)
    for (nid, side, kind), items in groups.items():
        node = nodes[nid]
        for it in items:
            it['other_cy'] = it['d'].cy if kind == 'out' else it['s'].cy
        spread(items, node, 'sy' if kind == 'out' else 'ty')

    for it in info:
        if it['mode'] != 'h':
            continue
        e, s, d = it['e'], it['s'], it['d']
        sy0, ty0 = it.get('sy', s.cy), it.get('ty', d.cy)
        if 0.5 < abs(sy0 - ty0) < 9:
            if s.y + 4 <= ty0 <= s.b - 4:
                it['sy'] = ty0
            elif d.y + 4 <= sy0 <= d.b - 4:
                it['ty'] = sy0
        sx = s.r if it['rightward'] else s.x
        tx = d.x if it['rightward'] else d.r
        it['sx'], it['tx'] = sx, tx
        dirn = 1 if it['rightward'] else -1
        n_in = len(groups[(d.id, it['dside'], 'in')])
        n_out = len(groups[(s.id, it['sside'], 'out')])
        it['n_in'], it['n_out'] = n_in, n_out

    # xm assignment
    step = 8
    for key, items in groups.items():
        nid, side, kind = key
        if len(items) < 2:
            continue
        for it in items:
            if 'xm' in it['e'] or 'xm_done' in it:
                continue
        dirn_any = 1 if items[0]['rightward'] else -1
        if kind == 'in':
            node = nodes[nid]
            down = sorted([i for i in items if i['sy'] < i['ty'] - 0.5], key=lambda i: i['sy'])
            up = sorted([i for i in items if i['sy'] > i['ty'] + 0.5], key=lambda i: -i['sy'])
            for lst in (down, up):
                for k, it in enumerate(lst):
                    if 'xm_done' in it:
                        continue
                    it['xm'] = it['tx'] - dirn_any * (16 + k * step)
                    it['xm_done'] = True
        else:
            down = sorted([i for i in items if i['ty'] > i['sy'] + 0.5], key=lambda i: -i['ty'])
            up = sorted([i for i in items if i['ty'] < i['sy'] - 0.5], key=lambda i: i['ty'])
            for lst in (down, up):
                for k, it in enumerate(lst):
                    if 'xm_done' in it:
                        continue
                    it['xm'] = it['sx'] + dirn_any * (16 + k * step)
                    it['xm_done'] = True

    # draw edges
    labels = []
    for it in info:
        e, s, d = it['e'], it['s'], it['d']
        kind = e.get('kind', 'flow')
        dash = ' stroke-dasharray="5 4"' if e.get('dash') else ''
        mk_end = ''
        mk_start = ''
        if kind == 'flow':
            mk_end = ' marker-end="url(#arr)"'
        elif kind == 'both':
            mk_end = ' marker-end="url(#arr)"'
            mk_start = ' marker-start="url(#arr)"'
        elif kind == 'inherit':
            mk_end = ' marker-end="url(#tri)"'
        elif kind == 'agg':
            mk_start = ' marker-start="url(#dia)"'
        elif kind == 'plain':
            pass
        lab = e.get('label')
        mode = it['mode']
        if mode == 'pts':
            pts = e['pts']
            lx, ly, anchor = e.get('lpos', (pts[0][0], pts[0][1] - 6, 'start'))
        elif mode == 'vert':
            x = s.x + s.w * e.get('vx', 0.22)
            if d.cy > s.cy:
                y1, y2 = s.b, d.y
            else:
                y1, y2 = s.y, d.b
            pts = [(x, y1), (x, y2)]
            lx, ly, anchor = x + 9, (y1 + y2) / 2 + 4, 'start'
        else:
            sx, tx = it['sx'], it['tx']
            sy = it.get('sy', s.cy)
            ty = it.get('ty', d.cy)
            xm = e.get('xm', it.get('xm'))
            if abs(sy - ty) < 0.5:
                pts = [(sx, sy), (tx, ty)]
                lx, ly, anchor = (sx + tx) / 2, sy - 7, 'middle'
            else:
                if xm is None:
                    xm = (sx + tx) / 2
                pts = [(sx, sy), (xm, sy), (xm, ty), (tx, ty)]
                first = abs(xm - sx)
                last = abs(tx - xm)
                where = e.get('lseg')
                if where is None:
                    where = 'first' if (it['n_in'] > 1 and it['n_out'] <= 1) or first >= last else 'last'
                    if it['n_out'] > 1 and it['n_in'] <= 1:
                        where = 'last'
                if where == 'first':
                    dirn = 1 if it['rightward'] else -1
                    if dirn == 1:
                        lx, ly, anchor = sx + 6, sy - 6, 'start'
                    else:
                        lx, ly, anchor = sx - 6, sy - 6, 'end'
                else:
                    lx, ly, anchor = (xm + tx) / 2, ty - 6, 'middle'
        if e.get('lpos'):
            lx, ly, anchor = e['lpos']
        path = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        svg.append(f'<path d="{path}" fill="none" stroke="{LINE}" stroke-width="1.4" stroke-linejoin="round"{dash}{mk_start}{mk_end}/>')
        if lab:
            labels.append((lab, lx, ly, anchor))

    # tree-style inheritance
    for t in spec.get('trees', []):
        p = nodes[t['parent']]
        kids = [nodes[k] for k in t['children']]
        bx = p.x + 16
        svg.append(f'<path d="M{bx} {kids[-1].cy} L{bx} {p.b}" stroke="{LINE}" stroke-width="1.4" fill="none" marker-end="url(#tri)"/>')
        for k in kids:
            svg.append(f'<path d="M{bx} {k.cy} L{k.x} {k.cy}" stroke="{LINE}" stroke-width="1.4" fill="none"/>')
        labels.append((t['label'], bx + 11, p.b + 15, 'start'))

    # nodes
    for n in nodes.values():
        dash = ' stroke-dasharray="5 4"' if n.dashed else ''
        svg.append(f'<rect x="{n.x}" y="{n.y:.1f}" width="{n.w}" height="{n.h:.1f}" rx="2" fill="{FILL}" stroke="{STROKE}" stroke-width="1.3"{dash}/>')
        svg.append(f'<line x1="{n.x}" y1="{n.y+n.head:.1f}" x2="{n.r}" y2="{n.y+n.head:.1f}" stroke="{SEP}" stroke-width="1"/>')
        fs = fit_font(n.lines, n.w)
        total = len(n.lines)
        for i, line in enumerate(n.lines):
            ty = n.y + (n.head / 2) + (i - (total - 1) / 2) * (fs + 2) + fs * 0.35
            svg.append(f'<text x="{n.cx}" y="{ty:.1f}" font-size="{fs:.1f}" font-weight="700" text-anchor="middle" fill="{TEXT}">{escape(line)}</text>')

    # labels (drawn after nodes so they sit on lines)
    for lab, lx, ly, anchor in labels:
        fs = 11.5
        wlab = len(lab) * fs * 0.54 + 8
        if anchor == 'middle':
            x0 = lx - wlab / 2
        elif anchor == 'start':
            x0 = lx - 3
        else:
            x0 = lx - wlab + 3
        svg.append(f'<rect x="{x0:.1f}" y="{ly-11:.1f}" width="{wlab:.1f}" height="15" fill="{BG}" opacity="0.92"/>')
        svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="{fs}" text-anchor="{anchor}" fill="{LABEL}">{escape(lab)}</text>')

    svg.append('</svg>')
    Path(out).write_text('\n'.join(svg), encoding='utf-8')


def N(*a, **k):
    return Node(*a, **k)


def E(frm, to, label=None, **k):
    d = dict(**{'from': frm, 'to': to})
    if label:
        d['label'] = label
    d.update(k)
    return d


SPECS = {}

# ---------------------------------------------------------------- Angar
SPECS['angar'] = dict(
    title='Angar Kitchen architecture',
    nodes=[
        N('guest', 'Guest', 14, 76, 124),
        N('cust', 'CustomerAccount', 14, 146, 124),
        N('admin', 'Admin', 14, 212, 124),
        N('kitchen', 'Kitchen', 14, 272, 124),
        N('waiter', 'Waiter', 14, 332, 124),
        N('cashier', 'Cashier', 14, 392, 124),
        N('client', 'ReactClient', 262, 234, 104, h=130),
        N('api', 'ExpressAPI', 452, 234, 100, h=130),
        N('mongo', 'MongoDB', 672, 104, 114),
        N('ollama', 'Ollama', 672, 182, 114),
        N('ssl', 'SSLCOMMERZ', 672, 260, 114),
        N('notify', 'Courier And\nNotifications', 672, 346, 114),
    ],
    edges=[
        E('cust', 'guest', 'optional login', kind='inherit', vx=0.15),
        E('guest', 'client', 'uses'),
        E('cust', 'client', 'uses'),
        E('admin', 'client', 'staff login'),
        E('kitchen', 'client', 'staff login'),
        E('waiter', 'client', 'staff login'),
        E('cashier', 'client', 'staff login'),
        E('client', 'api', 'HTTPS / SSE'),
        E('api', 'mongo', 'transactions'),
        E('api', 'ollama', 'local AI chat'),
        E('api', 'ssl', 'online payments'),
        E('api', 'notify', 'optional'),
    ])

# ---------------------------------------------------------------- GariSeba
SPECS['gariseba'] = dict(
    title='GariSeba architecture',
    nodes=[
        N('cust', 'Customer', 14, 72, 118, h=34),
        N('acct', 'CustomerAccount', 14, 136, 118, h=34),
        N('tech', 'Technician', 14, 204, 118, h=34),
        N('viewer', 'Viewer', 14, 270, 118, h=34),
        N('disp', 'Dispatcher', 14, 334, 118, h=34),
        N('owner', 'Owner', 14, 398, 118, h=34),
        N('client', 'ReactClient', 262, 234, 100, h=130),
        N('api', 'ExpressAPI', 452, 234, 100, h=130),
        N('mongo', 'MongoDB', 672, 90, 114),
        N('ai', 'AIProvider', 672, 162, 114),
        N('mail', 'ResendEmail', 672, 234, 114),
        N('sms', 'TwilioSMS', 672, 306, 114),
        N('av', 'ClamAV', 672, 378, 114),
    ],
    edges=[
        E('acct', 'cust', 'optional sign-in', kind='inherit', vx=0.15),
        E('disp', 'viewer', 'adds edit rights', kind='inherit', vx=0.15),
        E('owner', 'disp', 'adds owner rights', kind='inherit', vx=0.15),
        E('cust', 'client', 'uses'),
        E('tech', 'client', 'staff login'),
        E('viewer', 'client', 'staff login'),
        E('disp', 'client', 'staff login'),
        E('owner', 'client', 'staff login'),
        E('client', 'api', 'HTTPS + CSRF'),
        E('api', 'mongo', 'stores data'),
        E('api', 'ai', 'optional AI'),
        E('api', 'mail', 'optional email'),
        E('api', 'sms', 'optional SMS'),
        E('api', 'av', 'optional scan'),
    ])

# ---------------------------------------------------------------- NextHire
SPECS['nexthire'] = dict(
    title='NextHire architecture',
    nodes=[
        N('cand', 'Candidate', 12, 100, 100),
        N('vis', 'Visitor', 12, 232, 100),
        N('rec', 'Recruiter', 12, 364, 100),
        N('client', 'ReactClient', 176, 232, 102, h=150),
        N('api', 'ExpressAPI', 362, 232, 102, h=150),
        N('mongo', 'MongoDB', 548, 232, 90, h=170),
        N('user', 'User', 696, 92, 90),
        N('job', 'Job', 696, 162, 90),
        N('app', 'Application', 696, 232, 90),
        N('conn', 'Connection', 696, 302, 90),
        N('contact', 'Contact', 696, 372, 90),
    ],
    edges=[
        E('cand', 'vis', 'registers as', kind='inherit', vx=0.2),
        E('rec', 'vis', 'registers as', kind='inherit', vx=0.2),
        E('cand', 'client', 'uses'),
        E('vis', 'client', 'uses'),
        E('rec', 'client', 'uses'),
        E('client', 'api', 'REST + cookie'),
        E('api', 'mongo', 'Mongoose'),
        E('mongo', 'user', kind='agg'),
        E('mongo', 'job', kind='agg'),
        E('mongo', 'app', kind='agg'),
        E('mongo', 'conn', kind='agg'),
        E('mongo', 'contact', kind='agg'),
    ])
# fix: Candidate->Visitor goes downward, Recruiter->Visitor goes upward (vert edges handled by cy)

# ---------------------------------------------------------------- GitStack
SPECS['gitstack'] = dict(
    title='GitStack architecture',
    nodes=[
        N('inst', 'Instructor', 12, 82, 150),
        N('stud', 'Student', 12, 152, 150),
        N('fdev', 'FeatureDeveloper', 38, 220, 124, h=32),
        N('tdev', 'TestDeveloper', 38, 264, 124, h=32),
        N('rev', 'CodeReviewer', 38, 308, 124, h=32),
        N('web', 'WebClient', 240, 200, 100, h=120),
        N('api', 'ExpressAPI', 430, 146, 104, h=96),
        N('gate', 'TerminalGateway', 424, 384, 122),
        N('pg', 'PostgreSQL', 664, 84, 122),
        N('gitea', 'Gitea', 664, 178, 122),
        N('dock', 'DockerSandbox', 664, 296, 122, h=60),
    ],
    trees=[dict(parent='stud', children=['fdev', 'tdev', 'rev'], label='team role')],
    edges=[
        E('inst', 'web', 'uses'),
        E('stud', 'web', 'uses'),
        E('web', 'api', 'REST (HTTP)'),
        E('web', 'gate', 'WebSocket', xm=384, lpos=(392, 322, 'start')),
        E('api', 'pg', 'Prisma'),
        E('api', 'gitea', 'REST + webhook', kind='both'),
        E('api', 'dock', 'prepare repo'),
        E('gate', 'dock', 'PTY session'),
    ])

# ---------------------------------------------------------------- Norda
SPECS['ecommerce'] = dict(
    title='Norda E-commerce architecture',
    nodes=[
        N('vis', 'Visitor', 14, 96, 124),
        N('cust', 'Customer', 14, 188, 124),
        N('staff', 'Staff', 14, 290, 124),
        N('admin', 'Administrator', 14, 372, 124),
        N('front', 'Frontend', 262, 234, 104, h=130),
        N('api', 'ExpressAPI', 452, 234, 100, h=130),
        N('mongo', 'MongoDB', 672, 130, 114),
        N('ssl', 'SSLCOMMERZ', 672, 232, 114),
        N('opt', 'Optional\nServices', 672, 340, 114),
    ],
    edges=[
        E('cust', 'vis', 'optional account', kind='inherit', vx=0.15),
        E('vis', 'front', 'uses'),
        E('cust', 'front', 'uses'),
        E('staff', 'front', 'staff login'),
        E('admin', 'front', 'admin login'),
        E('front', 'api', 'HTTP JSON'),
        E('api', 'mongo', 'Mongoose'),
        E('api', 'ssl', 'online payments'),
        E('api', 'opt', 'optional'),
    ])

# ---------------------------------------------------------------- CarePulse
SPECS['carepulse'] = dict(
    title='CarePulse architecture',
    nodes=[
        N('user', 'User', 14, 130, 130),
        N('spec', 'Specialist', 14, 234, 130),
        N('admin', 'Administrator', 14, 338, 130),
        N('web', 'WebFrontend', 266, 234, 112, h=130),
        N('api', 'ExpressAPI', 474, 234, 112, h=130),
        N('mongo', 'MongoDB', 672, 234, 114, h=60),
    ],
    groups=[dict(ids=['api', 'mongo'], label='Docker Compose')],
    edges=[
        E('user', 'web', 'uses'),
        E('spec', 'web', 'specialist login'),
        E('admin', 'web', 'admin login'),
        E('web', 'api', 'HTTPS'),
        E('api', 'mongo', 'Mongoose'),
    ])

# ---------------------------------------------------------------- SpeechBot
SPECS['speechbot'] = dict(
    title='SpeechBot architecture',
    nodes=[
        N('user', 'User', 20, 110, 130),
        N('ui', 'BrowserUI', 214, 110, 130),
        N('ctrl', 'UIController', 408, 110, 130),
        N('core', 'SpeechCore', 602, 110, 140),
        N('store', 'LocalStorage', 214, 260, 130),
        N('rec', 'SpeechRecognition\nAPI', 408, 260, 130),
        N('syn', 'SpeechSynthesis\nAPI', 602, 260, 140),
        N('voices', 'DeviceVoices', 602, 380, 140),
    ],
    edges=[
        E('user', 'ui', 'interacts'),
        E('ui', 'ctrl', 'events'),
        E('ctrl', 'core', 'play'),
        E('core', 'syn', 'reads aloud', vx=0.5),
        E('syn', 'voices', 'uses', vx=0.5),
        E('ctrl', 'rec', 'dictation', vx=0.5),
        E('ctrl', 'store', 'saves', pts=[(430, 128), (430, 190), (279, 190), (279, 237)], lpos=(350, 184, 'middle')),
    ])

# ---------------------------------------------------------------- PDF RAG
SPECS['pdf-rag'] = dict(
    title='PDF RAG Study Assistant architecture',
    nodes=[
        N('user', 'User', 14, 226, 86),
        N('ui', 'Streamlit UI\n& CLI', 148, 226, 108, h=130),
        N('emb', 'EmbeddingStore', 344, 110, 128),
        N('ret', 'Retrieval', 344, 300, 128),
        N('pdf', 'PDFReader', 528, 74, 116),
        N('chunk', 'Chunker', 528, 128, 116),
        N('chroma', 'ChromaDB', 528, 206, 116),
        N('ans', 'AnswerGenerator', 528, 340, 116),
        N('groq', 'GroqLLM', 692, 340, 94),
    ],
    edges=[
        E('user', 'ui', 'ask'),
        E('ui', 'emb', 'index'),
        E('ui', 'ret', 'question'),
        E('emb', 'pdf', 'text'),
        E('emb', 'chunk', 'chunks'),
        E('emb', 'chroma', 'stores'),
        E('ret', 'chroma', 'query'),
        E('ret', 'ans', 'chunks'),
        E('ans', 'groq', 'prompt'),
    ])

# ---------------------------------------------------------------- Pac-Man
SPECS['pacman'] = dict(
    title='Pac-Man AI architecture',
    nodes=[
        N('player', 'Player', 14, 234, 78),
        N('ui', 'PygameUI', 140, 234, 100),
        N('game', 'GameSession', 290, 234, 104, h=230),
        N('pac', 'PacManAI', 490, 80, 108),
        N('ghost', 'Ghost', 490, 152, 108),
        N('maze', 'Maze', 490, 224, 108),
        N('exp', 'Experiment\nRunner', 490, 304, 108),
        N('rep', 'Replay\nRecorder', 490, 378, 108),
        N('plan', 'Planner', 676, 80, 110),
        N('search', 'SearchAlgorithms', 676, 152, 110),
        N('studio', 'MapStudio', 676, 224, 110),
        N('export', 'Exporter', 676, 340, 110),
    ],
    edges=[
        E('player', 'ui', 'input'),
        E('ui', 'game', 'drives'),
        E('game', 'pac', 'controls'),
        E('game', 'ghost', 'controls'),
        E('game', 'maze', 'uses'),
        E('game', 'exp', 'benchmarks'),
        E('game', 'rep', 'records'),
        E('pac', 'plan', 'asks route'),
        E('plan', 'search', 'runs', vx=0.5),
        E('studio', 'maze', 'saves map'),
        E('exp', 'export', 'results'),
        E('rep', 'export', 'timeline'),
    ])


if __name__ == '__main__':
    import sys
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)
    for name, spec in SPECS.items():
        render(spec, outdir / f'{name}.svg')
        print('wrote', name)
