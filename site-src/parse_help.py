import re, json, sys
src = open(sys.argv[1], encoding='utf-8').read()
start = src.index('All { get; } =')
s = src[start:src.index('public static HelpTopic? Find')]
consts = dict(re.findall(r'public const string (\w+) = "([^"]*)";', src))
i = 0; topics = []
def read_args(j):
    args = []
    while True:
        while s[j] in ' \t\r\n,': j += 1
        if s[j] == ')': return args, j+1
        if s.startswith('"""', j):
            e = s.index('"""', j+3); raw = s[j+3:e]
            lines = raw.split('\n')[1:-1]
            ind = min((len(l)-len(l.lstrip()) for l in lines if l.strip()), default=0)
            args.append('\n'.join(l[ind:] for l in lines)); j = e+3
        elif s[j] == '"':
            m = re.match(r'"((?:[^"\\]|\\.)*)"', s[j:]); args.append(m.group(1).encode().decode('unicode_escape') if '\\' in m.group(1) else m.group(1)); j += m.end()
        elif s[j] == '$': raise SystemExit('interpolated string at %d' % j)
        else:
            m = re.match(r'\w+', s[j:]); args.append(consts[m.group(0)]); j += m.end()
for m in re.finditer(r'new\(', s):
    if m.start() < i: continue
    args, i = read_args(m.end())
    topics.append(dict(zip(['id','group','title','summary','body','keywords'], args)))
json.dump(topics, open(sys.argv[2],'w'), ensure_ascii=False, indent=1)
print(len(topics), [t['id'] for t in topics])
