import bpy, math, os
from mathutils import Vector

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for a in list(bpy.data.actions): bpy.data.actions.remove(a)

def lin(c): return (c/12.92) if c<=0.04045 else ((c+0.055)/1.055)**2.4
def mat(name, hexc, glow=0.0, rough=0.45):
    rgb=[lin(int(hexc[i:i+2],16)/255) for i in (0,2,4)]+[1]
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=rgb; b.inputs['Roughness'].default_value=rough
    if glow:
        b.inputs['Emission Color'].default_value=rgb; b.inputs['Emission Strength'].default_value=glow
    return m
HAIR=mat('hair','4a2f26'); SKIN=mat('skin','e9a67c'); FUR=mat('fur','d9c6ba')
GREEN=mat('green','5f6b45'); LINE=mat('line','9aa06a'); DARK=mat('dark','1e1a1a',rough=0.2)
EYE=mat('eye','8a8079',0.3); WHITE=mat('white','f2efea'); PINK=mat('pink','b56a62'); GLOW=mat('glow','9ff0ff',2.0)

def finish(o,name,m,parent,bevel=0):
    o.name=name; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    if bevel:
        md=o.modifiers.new('b','BEVEL'); md.width=bevel; md.segments=4
    if parent:
        bpy.context.view_layer.update()
        o.parent=parent; o.matrix_parent_inverse=parent.matrix_world.inverted()
    return o
def ball(name,loc,scale,m,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=loc,rotation=rot)
    o=bpy.context.object; o.scale=scale
    return finish(o,name,m,parent)
def box(name,loc,size,m,parent=None,rot=(0,0,0),bevel=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot)
    o=bpy.context.object; o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,name,m,parent,bevel)
def cone(name,a,b,r,m,parent):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=r,radius2=0.01,depth=d.length,location=(a+b)/2)
    o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return finish(o,name,m,parent)
def empty(name,loc,parent=None):
    o=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(o); o.location=loc
    if parent:
        bpy.context.view_layer.update(); o.parent=parent; o.matrix_parent_inverse=parent.matrix_world.inverted()
    return o

root=empty('root',(0,0,0))
head=empty('head',(0,0,2.1),root)
ball('face',(0,0,2.1),(0.92,0.82,0.82),SKIN,head)
ball('hair_back',(0,0.2,2.32),(1.08,0.9,0.92),HAIR,head)
for i,(x,z,t) in enumerate([(-0.62,2.68,-0.5),(-0.22,2.74,-0.2),(0.2,2.75,0.25),(0.62,2.66,0.55)]):
    ball('bang%d'%i,(x,-0.62,z),(0.3,0.16,0.36),HAIR,head,(0,t,0))
cone('lock',(0.02,-0.72,2.8),(0.08,-0.92,2.12),0.15,HAIR,head)
for s in (-1,1):
    ball('side%d'%s,(s*0.82,-0.18,2.0),(0.22,0.35,0.55),HAIR,head,(0,s*-0.15,0))
    cone('ear%d'%s,(s*0.75,0.05,2.3),(s*1.95,0.05,2.02),0.42,HAIR,head)
    cone('earfur%d'%s,(s*0.85,-0.2,2.17),(s*1.7,-0.12,2.0),0.22,FUR,head)
    ball('eyew%d'%s,(s*0.36,-0.76,2.18),(0.23,0.08,0.19),WHITE,head)
    ball('iris%d'%s,(s*0.35,-0.83,2.17),(0.15,0.05,0.16),EYE,head)
    ball('pupil%d'%s,(s*0.35,-0.875,2.17),(0.075,0.025,0.09),DARK,head)
    ball('shine%d'%s,(s*0.35-0.06,-0.9,2.24),(0.035,0.012,0.035),GLOW,head)
    box('lash%d'%s,(s*0.39,-0.85,2.37),(0.46,0.05,0.055),DARK,head,(0,s*-0.2,0),0.015)
    ball('brow%d'%s,(s*0.3,-0.81,2.54),(0.11,0.045,0.11),DARK,head)
    box('stripe%d'%s,(s*0.19,-0.81,1.95),(0.42,0.04,0.08),PINK,head,(0,s*0.25,0),0.02)
ball('nose',(0,-0.84,1.88),(0.05,0.035,0.035),DARK,head)
mouth=box('mouth',(0,-0.79,1.69),(0.24,0.06,0.05),DARK,head,bevel=0.02)
cone('ahoge1',(0,0,3.15),(0.05,0,3.55),0.12,HAIR,head)
cone('ahoge2',(0.03,0,3.47),(-0.38,0,3.5),0.08,HAIR,head)

ball('body',(0,0,0.82),(0.62,0.5,0.62),GREEN,root)
ball('collar',(0,0,1.33),(0.46,0.4,0.13),GREEN,root)
ball('shirt',(0,-0.42,0.98),(0.24,0.12,0.28),WHITE,root)
for z in (0.55,0.75):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.6,minor_radius=0.014,location=(0,0,z))
    o=bpy.context.object; o.scale=(1,0.82,1); finish(o,'check',LINE,root)
box('belt',(0,-0.48,0.56),(0.6,0.1,0.11),DARK,root)
box('pouch',(0.5,-0.34,0.5),(0.26,0.2,0.3),GREEN,root,(0,0,0.5))
ball('button',(0.55,-0.45,0.54),(0.035,0.035,0.035),LINE,root)
ball('hover',(0,0,0.2),(0.34,0.3,0.1),GLOW,root)
tail=empty('tail',(0,0.45,0.6),root)
cone('tailfur',(0,0.4,0.55),(0.55,0.95,1.15),0.22,HAIR,tail)
paws={}
for s in (-1,1):
    p=empty('paw%d'%s,(s*1.0,-0.1,0.9),root); paws[s]=p
    ball('palm%d'%s,(s*1.0,-0.1,0.9),(0.24,0.22,0.27),HAIR,p)
    ball('pad%d'%s,(s*1.0,-0.31,0.85),(0.12,0.04,0.1),DARK,p)
    for k in (-1,0,1):
        ball('toe%d_%d'%(s,k),(s*1.0+k*0.13,-0.27,1.05-abs(k)*0.03),(0.065,0.05,0.07),DARK,p)

def anim(clip,obj,path,keys):
    obj.animation_data_create(); obj.animation_data.action=None
    base=Vector(getattr(obj,path)) if path!='rotation_euler' else Vector((0,0,0))
    for f,v in keys:
        val=Vector(v) if path=='scale' else base+Vector(v)
        setattr(obj,path,val); obj.keyframe_insert(path,frame=f)
    act=obj.animation_data.action; act.name=clip+'_'+obj.name
    tr=obj.animation_data.nla_tracks.new(); tr.name=clip
    st=tr.strips.new(clip,1,act)
    if hasattr(st,'action_slot') and not st.action_slot and act.slots: st.action_slot=act.slots[0]
    obj.animation_data.action=None; tr.mute=True
    setattr(obj,path,keys[0][1] if path=='scale' else base)

Z=(0,0,0)
anim('Idle',root,'location',[(1,Z),(30,(0,0,0.12)),(60,Z)])
anim('Idle',tail,'rotation_euler',[(1,Z),(15,(0,0,0.3)),(45,(0,0,-0.3)),(60,Z)])
for s in paws: anim('Idle',paws[s],'location',[(1,Z),(30,(0,0,0.08*s)),(60,Z)])
anim('Idle2',head,'rotation_euler',[(1,Z),(25,(0,0.18,0)),(55,(0,-0.18,0)),(80,Z)])
anim('Idle2',paws[1],'location',[(1,Z),(25,(0,-0.2,0.7)),(55,(0,-0.2,0.7)),(80,Z)])
one=tuple(mouth.scale)
anim('Talk',mouth,'scale',[(f,(one[0],one[1],one[2]*(3 if i%2 else 1))) for i,f in enumerate((1,6,11,16,21,26,31))])
anim('Talk',head,'rotation_euler',[(1,Z),(10,(0.08,0,0)),(20,(-0.03,0,0)),(31,Z)])

desk=os.path.join(os.path.expanduser('~'),'Desktop')
site=os.path.join(desk,'my-agent-oc')
if not os.path.isdir(site): site=desk
glb=os.path.join(site,'avatar.glb')
bpy.ops.export_scene.gltf(filepath=glb,export_format='GLB',export_animation_mode='NLA_TRACKS',export_apply=True)

JS='''const v = document.createElement('model-viewer');
v.src = 'avatar.glb'; v.setAttribute('camera-controls', ''); v.animationName = 'Idle'; v.autoplay = true;
v.style.cssText = 'position:fixed;right:16px;bottom:16px;width:280px;height:340px';
document.body.appendChild(v);
let talking = false, n = 0;
const play = name => { v.animationName = name; v.updateComplete.then(() => v.play()); };
setInterval(() => { if (!talking) play(++n % 3 ? 'Idle' : 'Idle2'); }, 6000);
new MutationObserver(() => {
  const m = document.getElementById('log').textContent.match(/Агент: [^\\n]*\\n$/);
  if (!m) return;
  const u = new SpeechSynthesisUtterance(m[0].slice(7)); u.lang = 'ru-RU';
  u.onstart = () => { talking = true; play('Talk'); };
  u.onend = u.onerror = () => { talking = false; play('Idle'); };
  speechSynthesis.cancel(); speechSynthesis.speak(u);
}).observe(document.getElementById('log'), { childList: true, subtree: true });
'''
page=os.path.join(site,'index.html')
if os.path.isfile(page):
    open(os.path.join(site,'avatar.js'),'w',encoding='utf-8').write(JS)
    html=open(page,encoding='utf-8').read()
    if 'avatar.js' not in html:
        tags='<script type="module" src="https://cdn.jsdelivr.net/npm/@google/model-viewer@4.0.0/dist/model-viewer.min.js"></script><script type="module" src="avatar.js"></script>'
        html=html.replace('</html>',tags+'</html>') if '</html>' in html else html+tags
        open(page,'w',encoding='utf-8').write(html)
print('OK:',glb)
