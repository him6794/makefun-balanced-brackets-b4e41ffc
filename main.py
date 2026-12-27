import os, re

I = os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O = os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
_BR = re.compile(rb'[()\[\]{}]')
_CLOSE = {41: 40, 93: 91, 125: 123}  # ) ] } -> ( [ {
_TRUE = b'true\n'
_FALSE = b'false\n'

names = sorted(f for f in os.listdir(I) if f.endswith('.in'))
if names:
    name = names[0]
    data = open(os.path.join(I, name), 'rb').read()
    if data == b'':
        lines = []
    else:
        lines = data.split(b'\n')
        if data.endswith(b'\n'):
            lines.pop()  # artifact after final LF; a real empty last line survives as ''
    out = []
    for line in lines:
        toks = _BR.findall(line)
        if not toks:
            out.append(_TRUE)
            continue
        stack = []
        stack_append = stack.append
        ok = True
        for tok in toks:
            b = tok[0]
            want = _CLOSE.get(b)
            if want is None:
                stack_append(b)
            elif not stack or stack.pop() != want:
                ok = False
                break
        out.append(_TRUE if ok and not stack else _FALSE)
    os.makedirs(O, exist_ok=True)
    open(os.path.join(O, name[:-3] + '.out'), 'wb').write(b''.join(out))
