import lupa,json
L=lupa.LuaRuntime(unpack_returned_tuples=True)
src=open('/tmp/pobchk/dp/src/TreeData/1_0/tree.lua').read()
t=L.execute(src)
def conv(o,depth=0):
    if lupa.lua_type(o)=='table':
        keys=list(o.keys())
        if keys and all(isinstance(k,int) for k in keys):
            return [conv(o[k],depth+1) for k in sorted(keys)]
        return {str(k):conv(v,depth+1) for k,v in o.items()}
    return o
nodes={}
for k,v in t['nodes'].items():
    nodes[int(k)]=conv(v)
classes=conv(t['classes'])
json.dump({'nodes':nodes,'classes':classes},open('tree10.json','w'))
cs=[(k,v.get('name'),v.get('classesStart')) for k,v in nodes.items() if v.get('classesStart')]
print(len(nodes),cs)
print([c['name'] for c in classes])
