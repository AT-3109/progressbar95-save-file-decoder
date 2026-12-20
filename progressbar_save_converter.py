import json; import time
cmds = ['en', 'de']; sand = '891001agij-178thta-hj-yqqiqq0-uqiqy12-s-jhgjgkf23-ush-1223-vaba' # the key 

def crypt(mode, data, name, endname):
    start = time.perf_counter(); out = ''; op = [1, -1]; ext = ['txt', 'json']
    if endname == '': endname = f'out_{name}.{ext[mode]}'
    if mode == 0: data = json.dumps(json.loads(data), separators=(',', ':')) # minify to remove spacing and line breaks (required)
    for idx, char in enumerate(data):
        key_char = sand[idx % len(sand)]
        crypted_char = (ord(char) + (op[mode]*ord(key_char))) % 256
        out += chr(crypted_char)
    if mode == 1: out = json.dumps(json.loads(out), indent=2) # make the output readable
    with open(endname, 'w', encoding='utf-8', errors='replace') as f: f.write(out)
    elapsed = 1000*(time.perf_counter() - start)
    print(f'{cmds[mode]}crypted to {endname} in {elapsed:.3f}ms')

while True:
    cmd = input('$').split()
    if len(cmd) in [2,3]:
        try:
            with open(cmd[1], 'r', encoding='utf-8') as f: contents = f.read()
            file_name = cmd[1][:cmd[1].rfind('.')] # trim file extension
            end_name = cmd[2] if len(cmd) > 2 else ''
            crypt(cmds.index(cmd[0]), contents, file_name, end_name)
            break
        except FileNotFoundError:
            print('file not found')
        except KeyError:
            print('bad command')
    else:
        print('wrong num of args')