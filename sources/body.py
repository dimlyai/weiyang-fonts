"""未央书黑 11 正文试字 • 100 × 100 design grid, 1000 UPM
Use Python 3, fonttools[woff], skia-pathops. All strokes and paths are local.
"""
import math
from font_io import save_font
import pathops as sk
from fontTools.svgLib.path import parse_path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

paths={}
advs={}
def char(c,w=100):
    global name
    name=c
    assert name not in paths,c
    paths[name]=sk.Path()
    advs[name]=round(10*w)
def path(d):
    p=sk.Path()
    parse_path(d,p.getPen())
    return p
def merge(p,op=sk.PathOp.UNION):
    paths[name]=sk.op(paths[name],p,op)
def fill(d):
    for q in d.split('|'):merge(path(q))
def detail(d):
    # Retune the compound outlines that were drawn freehand. Keep Latin unchanged.
    if not han():return fill(d)
    trim={'每':1.31,'满':1.03,'武':1.35,'动':1.32,'色':1.14,'将':1.20,
          '城':1.24,'风':1.05,'孙':1.07,'态':1.09,'级':1.0,'名':1.02}.get(name,1.19)
    for q in d.split('|'):
        base=path(q)
        edge=sk.Path(base)
        edge.stroke(trim,sk.LineCap.ROUND_CAP,sk.LineJoin.ROUND_JOIN,3)
        edge.convertConicsToQuads(.026)
        merge(sk.op(base,edge,sk.PathOp.DIFFERENCE))
def erase(d):merge(path(d),sk.PathOp.DIFFERENCE)
def s(d,w=6,rounding=False):
    for part in d.split('|'):
        p=path(part)
        p.stroke(w,sk.LineCap.ROUND_CAP if rounding else sk.LineCap.BUTT_CAP,sk.LineJoin.MITER_JOIN,3)
        p.convertConicsToQuads(.03)
        merge(p)
def line(x,y,X,Y,w=6): s(f'M{x} {y}L{X} {Y}',w)
def angled(x,y,X,Y,a=6.7,b=5,curve=0):
    ln=math.hypot(X-x,Y-y)
    u=(X-x)/ln;v=(Y-y)/ln
    def pt(i,j):return f'{x+i*u-j*v} {y+i*v+j*u} '
    fill('M'+pt(.12*a,-a/2)+'C'+pt(ln*.32,curve-a*.44)+pt(ln*.65,curve-b*.47)+pt(ln,-b/2)+'L'+pt(ln-.08*b,b/2)+'C'+pt(ln*.65,curve+b*.5)+pt(ln*.32,curve+a*.46)+pt(0,a/2)+'Z')
def dot(x,y,X,Y,w=7):angled(x,y,X,Y,w*.72,w, -1.0)
def h(x,y,r,w=5.4):
    l=r-x;t=w/2
    fill(f'M{x} {y-t} C{x+l*.23} {y-.89*t} {x+l*.70} {y-.94*t} {r} {y-1.04*t} L{r} {y+t} Q{x+l*.5} {y+.87*t} {x} {y+t*1.03}Z')
def v(x,y,b,w=6.6):
    z=w*.5
    detail(f'M{x-z} {y} L{x+z} {y} Q{x+.91*z} {(y+b)*.5} {x+z} {b} L{x-z} {b} Q{x-.91*z} {(y+b)*.5} {x-z} {y}Z')
def box(x,y,r,b,w=6.6,t=5.5,feet=0):
    h(x-w/2,y,r+w/2,t)
    v(x,y-t/2,b+t/2+feet,w);v(r,y-t/2,b+t/2+feet*.5,w)
    h(x,b,r,t)
def sweep(d,width=6.5):s(d,width)
def topRen(x=50,t=7,b=38):
    detail(f'M{x-3} {t} L{x+3} {t-.25} Q72 {b-10} 96 {b-3} L92 {b+4} Q69 {b-5} {x} {t+6.4} Q32 {b-6} 8 {b+5} L4 {b-1} Q31 {b-13} {x-3} {t}Z')
def side(x=22):
    s(f'M{x+9} 7 Q{x+2} 32 5 48',6.7)
    v(x-2,30,94,6.7)
def heart():
    angled(17,69,8,88,5.7,7.3,-1.1)
    detail('M26.1 66.3 L33.85 65.93 C33.6 84.62 34.2 85.91 47.02 86.13 L59.89 86.09 Q67.27 86.03 68.47 75.22 Q68.72 73.02 70.57 74.03 L75.11 77.46 C73.82 90.64 68.93 92.46 60.39 92.46 H43.04 C27.52 92.46 26.21 89.43 26.1 66.3Z')
    dot(45,64,55,76,6.8);dot(79,66,93,84,7.2)
# Broad entries, thinner finishes. Keep the three separate drops of the water
# radical recognisable even when the lower one sits next to a dense component.
def water():
    brush((10.94,10.28),(16.56,14.11),(22.28,18.34),(26,22.32),7.86,7.13,4.05,.26)
    brush((6.82,33.98),(11.53,37.5),(17.29,41.25),(22.02,45.64),7.86,7.16,4.13,.29)
    brush((10.07,91.12),(14.91,79.97),(19.91,66.02),(23.08,56.25),9.02,8.62,4.57,-.25)
def silk():
    # Two successive turns. The space just before each turn is left open.
    detail('M22.53 5.72 Q27.12 6.35 30.17 8.2 Q22.37 24.67 13.66 35.83 L28.94 34.93 L26.57 40.94 L7.53 42.08 Q2.68 41.85 5.79 36.25 C12.24 26.93 17.74 16.98 22.53 5.72Z')
    detail('M31.44 24.05 Q34.93 24.71 38.28 26.8 Q27.64 47.96 14.53 59.47 Q26.3 58.38 34.78 56.75 L34.65 62.75 Q17.49 65.11 8.88 66.43 Q3.37 66.79 5.85 61.74 C15.51 50.54 25.33 36.39 31.44 24.05Z')
    brush((5.56,86.14),(16.75,84.64),(27.54,81.17),(36.26,77.85),7.98,7.56,4.9,-.26)

def fu():
    v(12,12,94)
    detail('M9 10.55 H36.71 Q41.24 10.42 39.81 15.08 C37.82 22.32 33.91 32.26 30.02 38.82 C48.95 60.87 40.39 78.09 23.93 74.02 Q20.04 73.39 19.07 69.08 Q18.76 67.7 20.77 67.98 C38.28 69.16 37.35 55.78 22.07 39.61 Q27.09 29.44 32.01 17.18 H9Z')
def leaf():
    h(6,18,94,5.4);v(31,6,29);v(69,6,29)
def twoV():
    v(73,16,72,6.1);hook(90,6,93,6.6,14)
def ear():
    h(40,21,95,5.5);v(67,6,33);dot(46,8,58,16,6)
def person(x=55,y=13):
    detail(f'M{x-3.5} {y} L{x+3.5} {y} C{x+3.2} 55 {x-10} 78 {x-39} 93 L{x-43} 87 Q{x-4} 67 {x-3.5} {y}Z')
    detail(f'M{x-1} {y+10} L{x+4.5} {y+8} Q{x+8} 64 96 85 L91 92 Q{x+3} 74 {x-1} {y+10}Z')
def li(x,y,r,b,k):
    h(x,y,r,6.1)
    s(f'M{r} {y-3} Q{r-.8} {b-16} {r-4.5} {b-7} Q{r-6} {b+1} {r-22} {b-2}',7)
    detail(f'M{k-3} 6H{k+4.2} C{k+4} 53 {k-2} 74 {x-4} 94 L{x-8} 88 C{k-6} 70 {k-3} 54 {k-3} 6Z')
def mu(x,y,b):
    v(x,25,b)
    s(f'M{x-2} {y}Q{x-8} 58 {x-23} 71',6.1)
    angled(x+1,y+5,x+20,64,5.3,6.5,-.8)
def leftmill(x=64):
    s(f'M92 10Q80 15 {x} 16V43Q{x} 74 {x-13} 91',6.5)
    h(x,40,96,5.8);v((x+96)/2+2,40,94,6.9)

# K holds the original upright construction. Pen pressure is independent.
K=.29
FLOW=.88

plain_s,plain_h,plain_v,plain_angled,plain_dot=s,h,v,angled,dot
def han(): return 0x4e00<=ord(name)<=0x9fff
def pointstr(x,y):return f'{x:.4f} {y:.4f} '
def local(x,y,u,v):
    def convert(a,b):return pointstr(x+u*a-v*b,y+v*a+u*b)
    return convert

# Shoulder-to-shoulder runs, free strokes and planted base strokes have
# different attitudes. Elevation and bow are in the 100-unit design grid.
# The third number sets the middle pressure, separate from the terminal.
# Entries are indexed by the optical row of the horizontal in each drawing.
HANDS={
    '一':{52:(1.69,1.17,.864)},
    '三':{18:(2.32,.61,.889),50:(2.54,.20,.836),84:(.61,1,.93)},
    '主':{26:(1.72,.59,.88),55:(1.99,.17,.86),89:(.54,.79,.931)},
    '全':{40:(1.09,.12,.889),61:(1.92,.41,.876),87:(.5,.65,.924)},
    '国':{29:(1.23,.26,.911),50:(1.58,.1,.885),74:(.43,.45,.92)},
    '天':{16:(2.19,.47,.867),43:(1.09,.72,.907)},
    '未':{25:(2.14,.32,.878),47:(1.07,1.02,.913)},
    '正':{16:(1.87,.64,.877),49:(1.93,.23,.866),87:(.47,.79,.937)},
    '云':{18:(2.34,.35,.868),46:(.95,1.05,.908)},
    '动':{16:(2.02,.19,.843),42:(1.22,.57,.911)},
    '武':{15:(1.96,.24,.858),33:(1.25,.81,.915),54:(1.28,.14,.904)},
    '将':{59:(2.02,.55,.895)},
    '体':{26:(1.59,.59,.912),75:(1.77,.26,.883)},
    '活':{38:(1.87,.6,.884)},'时':{30:(1.65,.52,.886)},
    '每':{17:(2.03,.4,.881),55:(.88,.84,.912)},
    '上':{37:(1.92,.14,.88),86:(.35,1.24,.94)},
    '下':{15:(1.06,.98,.897)},
    '里':{71:(1.42,.26,.883),88:(.54,.85,.92)},
    '开':{15:(1.84,.64,.874),48:(.78,1.01,.913)},
    '阵':{23:(1.86,.45,.871),71:(1.04,.76,.915)},
    '等':{14:(1.29,.2,.889),34:(1.52,.3,.894),48:(.9,.84,.933),63:(1.27,.4,.915)},
    '满':{19:(1.5,.33,.902),35:(.87,.64,.925)},
    '建':{17:(1.13,.21,.925),30:(1.12,.52,.937),45:(1.29,.12,.929),58:(1.62,.09,.884),72:(.71,.53,.909)},
    '新':{19:(1.47,.25,.897),42:(.89,.47,.918),56:(1.39,.19,.893)},
    '再':{13:(1.53,.39,.887),69:(.73,.75,.92)},
    '兵':{37:(1.78,.34,.875),62:(.72,.83,.921)},
    '持':{19:(1.74,.18,.883),37:(.89,.56,.92),55:(1.35,.19,.9)},
    '黑':{55:(1.22,.3,.907),68:(.72,.77,.931)},
    '江':{18:(1.92,.36,.875),86:(.62,.89,.934)},
    '录':{12:(1.06,.25,.922),26:(1.27,.08,.899),42:(.91,.64,.918)},
    '余':{40:(1.6,.13,.894),55:(.91,.8,.927)},
    '部':{19:(1.53,.21,.88),44:(.78,.54,.916)},
    '有':{22:(1.17,.84,.899)},'万':{15:(1.42,.96,.902)},
    '任':{50:(1.79,.49,.894),87:(.64,.73,.922)},
    '策':{16:(1.4,.19,.884),38:(.92,.74,.907)},
}
# These bars meet two uprights. Put the entry and release inside the joints.
INSIDE={'日':(51,), '时':(51,), '最':(24,58,70),'累':(24,),'有':(54,70),
        '能':(56,70),'自':(43,65),'取':(34,55),'消':(53,70),'用':(38,62),
        '明':(47,37,60),'山':(83,),'里':(33,),'再':(50,), '得':(26,),
        '提':(26,),'限':(31,),'角':(50,69),'间':(55,),'已':(44,)}
FOLDS={'刷':51,'有':38,'满':50,'能':41,'消':36,'再':31,'角':31,'间':13,'创':41,'策':52}
def h(x,y,r,w=5.4,rise=None,join=False):
    if not han():return plain_h(x,y,r,w)
    d=r-x
    if d<8:return plain_h(x,y,r,w)
    t=w*(.435 if name not in "数多级参中积未最剩云" else .422)
    row=round(y)
    scale=min(1,d/44)
    inside=row in INSIDE.get(name,())
    joint=join or FOLDS.get(name)==row
    if joint and not join:
        # Let the shoulder, not the horizontal cap, own the outside corner.
        x0={'刷':55,'有':81,'满':92,'能':44,'消':88,'再':82,'角':83,
            '间':86.69,'创':50.44,'策':82.19}[name]
        d=min(d,x0-x+.47)
    base=y>=80
    short=d<58
    if inside:
        lift,bow,mid=(.58 if row>=54 else .95)*scale,.28*scale,.948
    elif joint:
        lift,bow,mid=.94*scale,.24*scale,.924
    elif base:lift,bow,mid=.54,min(1,d*.011),.932
    elif short:lift,bow,mid=1.82*scale,.32*scale,.881
    elif d<77:lift,bow,mid=1.68,.53,.895
    else:lift,bow,mid=1.09,.88,.907
    if not joint and not inside:
        lift,bow,mid=HANDS.get(name,{}).get(row,(lift,bow,mid))
    if rise is not None:lift=rise
    if name=='日':lift=.87
    # The cap of a fold sits flush with the following vertical. A free
    # stroke accelerates after the left edge and settles before release.
    left= .5*lift+.56*bow
    right=left-lift
    if joint:left=lift;right=0
    c=.41 if short else .53 if base else .46
    center=left-lift*c-bow
    lt=t*(.977 if inside else 1.042 if base else 1.088)
    rt=t*(.993 if inside or joint else 1.093 if base else 1.132)
    mt=t*mid
    cut=min(1,d/29)*(.38 if inside or joint else .88 if base else 1.12)
    # A shallow, nearly upright cut on the grounding stroke. The
    # steeper short stroke leaves the paper a little earlier.
    if base: cut*=.46
    if row<=26:cut*=.77
    cap=.42 if joint or inside else .55 if base else 1.19 if short else .85
    if name=='三' and row==50:cap=1.27
    if name in '武兵开天每' and d>79:cap=.42
    if name in '全余' and row<42:cap=.62;cut*=.71
    p=lambda a,b: pointstr(x+a,y+b)
    m=d*c
    # Use a common tangent at the waist. The lower edge eases into the
    # right-hand corner slightly before the upper one.
    def edge(side,back=False):
        start=left+side*lt
        end=right+side*rt
        waist=center+side*mt
        slope=(-lift-.38*bow+.07*side)/d
        a=(1.21+.42*cut,start) if side<0 else (1.25,start)
        z=(d-1.41-.34*cap,end) if side<0 else (d-1.04-.51*cap,end)
        c1=(m*.36,start-.14*lift-.12*bow-.15*side)
        c2=(m*.58,waist-slope*m*.42)
        c3=(m+(d-m)*.43,waist+slope*(d-m)*.43)
        c4=(d-.179*(d-m),end-.19*bow-(.21 if side>0 else .04))
        ctrl=[a,c1,c2,(m,waist),c3,c4,z]
        if back:ctrl.reverse()
        u,v,k,g,f,e,j=[p(*pt) for pt in ctrl]
        return u+'C'+v+k+g+'C'+f+e+j
    a=right-rt;b=right+rt
    i=left-lt;j=left+lt
    fill('M'+edge(-1)
        +'Q'+p(d+.39-.2*cap,a+.04)+p(d+.28,a+1.24+.35*cap)
        +'L'+p(d+.14-.58*cap,b-1.04)
        +'Q'+p(d-.13-.78*cap,b+.08)+edge(1,True)
        +'Q'+p(-.44,j+.17)+p(-.23,j-1.19)
        +'L'+p(-.13+.65*cut,i+.83)
        +'Q'+p(.12+.72*cut,i-.04)+p(1.21+.42*cut,i)+'Z')
def v(x,y,b,w=6.6,lean=0):
    if not han():return plain_v(x,y,b,w)
    t=w*(.482 if name not in "数多级参中积未最剩云" else .468)
    d=b-y
    if d<7:return plain_v(x,y,b,w)
    k=K*min(d/46,1)
    def P(l,j):return pointstr(x+l+lean*k*j/d,y+j)
    fill('M'+P(-t+.68,0)+'Q'+P(-t-.13,-.06)+P(-t,.9)
        +'C'+P(-t+.34*k,.3*d)+P(-t+.56*k,.61*d)+P(-t,d-1.48)
        +'Q'+P(-t-.08,d+.1)+P(-t+1.37,d+.08)
        +'L'+P(.44,d-.06)+'Q'+P(t+.27,d)+P(t,d-2.69-k)
        +'C'+P(t-.53*k,d*.66)+P(t+.11*k,d*.28)+P(t+.26*k,1.66)
        +'Q'+P(t+.26*k,0)+P(t-1,-.13)+'Z')
# Keep the entire outer turn and the starting width of 08. The lower edge
# now rolls up under a single rounded lip. The inner edge lifts gently.
def turnback(x,bottom,half,reach,depth,skew=0.0,slope=0.0):
    a=half; r=reach; g=depth
    k=min(1,r/17)
    neck=min(.45*g,.32*(r-a))
    z=-a-neck
    foot=z-.045*(r+z)
    def p(i,j):return pointstr(x+i-j*slope, bottom+j)
    free=r+foot
    ease=min(1,max(.12,(free-2)/9))
    span=.31
    roundness=1.02
    up=.044*ease*g+.40*skew
    if name=='将':
        span=.269;roundness=.91;up=.20
    if name=='动':
        span=.277;roundness=.946;up=.33
    if name=='孙':
        up=.27 if x<40 else .49
    # A continuous tangent at the bottom and both sides of the terminal.
    edge=-r-.31*k
    h=-g-up
    off=min(k*roundness*2.12,.29*free)
    endX=edge+off
    middleY=h+(.164 if name in '将动' else .212)*g
    sweep=.667 if name in '将动' else .551
    return ('C'+p(a,-.36*g)+p(a-.49*g,.01)+p(foot,0)
            +'C'+p(foot-span*free,0)+p(edge,-sweep*g)+p(edge,middleY)
            +'C'+p(edge,middleY-.115*g)+p(edge+.32*off,h-.025*g)+p(endX,h)
            +'C'+p(endX+.267*(z-endX),h+.025*g*.267*(z-endX)/(.68*off))+p(z-.38*(z-endX),-g)+p(z,-g)
            +'Q'+p(-a,-g)+p(-a,-g-neck))

def shoulder(x,y,a,t,run):
    # Subtle swelling on the last part of the horizontal. The inside
    # and outside of the shoulder are rounded independently.
    v=t*.439
    d=min(22,max(a+4,run-.36))
    p=pointstr
    fill('M'+p(x-d,y-v+.08)
         +'C'+p(x-d*.66,y-v-.04)+p(x-a-2,y-v-.49)+p(x+a-2.45,y-v-.41)
         +'Q'+p(x+a,y-v-.45)+p(x+a,y-v+2.03)
         +'L'+p(x+a-.36,y+v+2.53)+'L'+p(x-a+.035,y+v+2.24)
         +'Q'+p(x-a+.035,y+v+.37)+p(x-a-1.93,y+v+.34)
         +'C'+p(x-a-3.7,y+v+.41)+p(x-d*.7,y+v+.21)+p(x-d,y+v-.25)+'Z')
def hook(x,y,b,w=6.7,n=14):
    # Full, short, and inner hooks need different room for the return.
    a=w*.484; d=b-y
    reach=n+1.56
    lift=.31
    factor=1.086
    if name in '时将等持得' and x>50: # 寸
        reach+=.32;lift=.41
    elif name=='孙':
        reach+=.68 if x>40 else -.41
        b+=.05 if x>40 else -.89
        lift=.25 if x>40 else .78
    elif name in '录水余字累':
        reach+=.32;lift=1.06
    elif name in '间有角可河再消':
        reach+=.91;lift=.28
    elif name in '刷新满能团预提创游' or n<14:
        reach-=.23;lift=.23;factor=1.042
    if name=='满':reach-=1.5
    if name=='得':reach-=.96
    if name=='水':reach+=.27;lift=1.14;factor=1.115
    if name=='录':reach+=.83;lift=.69;factor=1.112
    if name=='孙':factor=1.075 if x>40 else 1.049
    if reach<13:factor=1.018
    fold={'刷':(51,5.1,24),'有':(38,5.7,29),'满':(49.5,5.15,26),
          '能':(41,5.5,24),'消':(36,5.6,26),'再':(31,5.5,26),
          '角':(31.1,5.55,27),'间':(13.42,5.73,29),'创':(41.12,5.48,24)}
    if name in fold and not (name in '刷创' and x>70):
        cy,th,run=fold[name]
        shoulder(x,cy,a,th,run)
    # In 将, preserve the radius and the weight around the low turn.
    heel=w*.618 if name=='将' else a*1.04
    g=factor*w*(1 if name=='将' else .844)
    x1=x+.17
    # Give a heavy terminal a longer run-in so it does not swell abruptly.
    pre=(heel-a)*.8
    fill('M'+pointstr(x-a,y)+'Q'+pointstr(x+.10,y-.42)+pointstr(x+a,y+.22)
         +'C'+pointstr(x+a-.26,y+.27*d)+pointstr(x+a-.25+pre,y+.59*d)+pointstr(x1+heel,b-g-4.15)
         +turnback(x1,b,heel,reach,g,lift)
         +'C'+pointstr(x1-heel,b-g-7.24)+pointstr(x-a+.31-.61*pre,y+.43*d)+pointstr(x-a,y)+'Z')

def folded(x,y,stem,foot,b,reach,w=6.65,t=5.8):
    # 横折钩. The outer edge runs in slightly before the hook.
    a=w*.483; heel=w*.615 if name=='动' else a*1.045
    g=w*(1 if name=='动' else .84)*(1.113 if reach>20 else 1.055 if reach>=14 else 1.011); top=y-t*.435
    lift=.54
    if name in '力动万与': lift=.91
    if name in '绍策游城':lift=.21
    if name in '明用练':lift=.27
    if x is not None:h(x,y,stem+.9,t,join=True)
    shoulder(stem,y,a,t,stem-x if x is not None else 28)
    d=b-g-4.2-top
    slope=(stem-foot)/max(d,5)
    fill('M'+pointstr(stem-a,top+.14)+'L'+pointstr(stem+a-1.43,top+.02)
        +'Q'+pointstr(stem+a+.12,top-.08)+pointstr(stem+a,top+1.68)
        +'C'+pointstr(stem+a-.04*d*slope,top+.23*d)+pointstr(foot+a+.32*d*slope+.57*(heel-a),top+.62*d)+pointstr(foot+heel,b-g-4.2)
        +turnback(foot,b,heel,reach,g,lift,slope*.24)
        +'C'+pointstr(foot-a+.31*d*slope-.6*(heel-a),top+.62*d)+pointstr(stem-a-.05*d*slope,top+.29*d)+pointstr(stem-a,top+.14)+'Z')

def upturn(x,y,r,b,w=6.65,rise=18):
    # 竖弯钩. The stem and heel flow into a broad bottom. Place the
    # inner return a little further right, keeping a dry, blunt finish.
    w*=.818
    a=.607*w
    large=name in '七已色'
    j=1.11 if large else 1.056
    thick=j*w
    end=thick-.057*w
    span=r-x
    R=min(w*2.11,span*.429+a,(b-y)*.665)
    left=x-a; L=left+R
    D=min(w*1.68,span*.405,rise*.576)
    H=r-D
    tail=b-rise
    cap=r+.328*w
    z=R-2*a
    p=pointstr
    fill('M'+p(left,y)+'L'+p(x+a,y)+'L'+p(x+a,b-R)
        +'C'+p(x+a,b-R+.554*(R-thick))+p(L-.57*z,b-thick)+p(L,b-thick)
        +'C'+p(L+.37*(H-L),b-thick)+p(H-.27*(H-L),b-end)+p(H,b-end)
        +'C'+p(H+.596*(D-.38*w),b-end)+p(r-.565*w,b-end-.218*(rise-end))+p(r-.347*w,tail+1.09)
        +'Q'+p(r-.34*w,tail-.52)+p(r-.127*w,tail+.17)
        +'L'+p(cap-.69,tail+.412*w)
        +'Q'+p(cap+.12,tail+.489*w)+p(cap,tail+.66*w)
        +'C'+p(cap-.131*w,b-.241*rise)+p(H+.648*(cap-H),b)+p(H,b)
        +'L'+p(L,b)
        +'C'+p(L-.608*R,b)+p(left,b-.406*R)+p(left,b-R)+'Z')

def box(x,y,r,b,w=6.6,t=5.5,feet=0):
    # Counter and exterior share the same drift. The roof is quicker than
    # the closing stroke. Keep the original verticals and lower-right turn.
    a=w*.482; u=t*.438
    z=min((b-y)*.047,1.35)*K
    R=min(.98*w,(b-y)*.222)
    l=x-a; right=r+a; low=b+u
    d=r-x; f=min(d/60,1)*min((b-y)/28,1)
    L=y-u+.81*f; T=y-u-.59*f
    def run(a,Y,z,Z,depth):
        return 'C'+pointstr(a+(z-a)*.29,Y+(Z-Y)*.29-depth)+pointstr(a+(z-a)*.68,Y+(Z-Y)*.68-depth*.71)+pointstr(z,Z)
    fill(f'M{l+.84} {L} '+run(l+.84,L,right-1.85,T,.36*f)+
         f'Q{right+.17} {T} {right} {T+2.09} L{right-z} {low-R} Q{right-z} {low+.1} {right-z-R} {low} '+
         run(right-z-R,low,x+z+a,low+.36*f,.91*f)+
         f'L{x+z+a-.39} {low+.45*feet+.36*f} H{l+z+.83} Q{l+z-.08} {low+.44*feet+.36*f} {l+z} {low-1.42} L{l} {L+.76} Q{l} {L} {l+.84} {L}Z')
    erase(f'M{x+a} {L+2*u} '+run(x+a,L+2*u,r-a,T+2*u,.87*f)+
          f'L{r-a-z} {b-u-1.7} Q{r-a-z} {b-u} {r-a-z-1.9} {b-u} '+
          run(r-a-z-1.9,b-u,x+a+z,b-u+.36*f,.44*f)+'Z')

def angled(x,y,X,Y,a=6.7,b=5,curve=0):
    if not han():return plain_angled(x,y,X,Y,a,b,curve)
    L=math.hypot(X-x,Y-y);P=local(x,y,(X-x)/L,(Y-y)/L)
    u=FLOW
    if a>b:a*=1.024+.044*u;b*=.89-.205*u
    elif b>a:a*=.924-.13*u;b*=.89+.07*u
    else:a*=.82;b*=.81
    curve+=(-.66 if X>x else .75)*u*min(1,L/30)
    fill('M'+P(.6,-a*.46)+'C'+P(.26*L,curve-a*.52)+P(.72*L,curve-b*.55)+P(L-.16*b,-.49*b)
        +'C'+P(L+.11*b,-.36*b)+P(L+.05*b,.42*b)+P(L-.22*b,.48*b)
        +'C'+P(.67*L,curve+.42*b)+P(.23*L,curve+.51*a)+P(.22*a,.55*a)
        +'Q'+P(-.26*a,.36*a)+P(.6,-.46*a)+'Z')


def dot(x,y,X,Y,w=7):
    if not han():return plain_dot(x,y,X,Y,w)
    d=math.hypot(X-x,Y-y);P=local(x,y,(X-x)/d,(Y-y)/d)
    t=w*.913;g=.54
    fill('M'+P(.12,-t*.45)+'C'+P(.33*d,-t*.57)+P(.76*d,-t*.54)+P(d,-t*.23)
         +'Q'+P(d+.16*t,-t*.11)+P(d-.04*t,t*.18)
         +'L'+P(d-.15*t,t*(.34+.1*g))+'Q'+P(d-.26*t,t*.56)+P(d-.5*t,t*.44)
         +'C'+P(d*.55,t*(.22+.24*g))+P(.3*d,t*.4)+P(0,t*.29)
         +'Q'+P(-.18*t,t*.12)+P(.12,-t*.45)+'Z')
def brush(A,B,C,D,wide,belly,tip,exit_bias=0):
    # Separate cubic edges allow pressure changes on the two shoulders.
    def offset(a,b,n,t=0):
        delta=b-a
        return complex(t,n)*delta/abs(delta) if abs(delta)>.0001 else 0j
    P=lambda z:pointstr(z.real,z.imag)
    a,b,c,d=map(lambda z:complex(*z),(A,B,C,D))
    wide*=.811;belly*=.762;tip*=.734
    v0=offset(a,b,wide*.5)
    v1=offset(a,c,belly*.54)
    v2=offset(b,d,belly*.49)
    v3=offset(c,d,tip*.5)
    cap=offset(c,d,0,tip*.19)
    fill('M'+P(a-v0)+'C'+P(b-v1)+P(c-v2)+P(d-v3)
         +'Q'+P(d+cap*1.75+exit_bias*v3)+P(d+v3)
         +'C'+P(c+v2)+P(b+v1)+P(a+v0)
         +'Q'+P(a+offset(a,b,0,-wide*.22))+P(a-v0)+'Z')

def downleft(x,y,cx,cy,X,Y,w=6.5):
    k=FLOW
    brush((x,y),((x+2*cx)/3+.86*k,(y+2*cy)/3),((X+2*cx)/3+1.4*k,(Y+2*cy)/3),(X,Y),w*1.41,w*(1.167+.069*k),w*(.76-.29*k),-.18)
def downright(x,y,cx,cy,X,Y,w=6.5):
    k=FLOW
    brush((x,y),((x+2*cx)/3-.86*k,(y+2*cy)/3),((X+2*cx)/3-1.3*k,(Y+2*cy)/3+2.25*k),(X,Y),w*(1.29-.14*k),w*(1.19+.136*k),w*(.72-.22*k),.18)
def line(x,y,X,Y,w=6):
    if not han():return plain_s(f'M{x} {y}L{X} {Y}',w)
    if X<x:x,y,X,Y=X,Y,x,y
    angled(x,y,X,Y,w*1.08,w*.92,.82*FLOW if Y<=y else -.4)
def s(d,w=6,rounding=False):
    if not han():return plain_s(d,w,rounding)
    # Rebuild free single strokes with pressure. Compound folds keep their joints.
    for part in d.split('|'):
        p=path(part)
        seg=list(p.segments)
        if len(seg)==3 and seg[-1][0]=="endPath" and seg[0][0]=='moveTo':
            x,y=seg[0][1][0];verb,pts=seg[1];X,Y=pts[-1]
            if verb=='qCurveTo' and len(pts)==2:
                (cx,cy)=pts[0]
                if X<x and Y>y+2:downleft(x,y,cx,cy,X,Y,w);continue
                if X>x and Y>y+2:downright(x,y,cx,cy,X,Y,w);continue
                if Y<y and X>x:downleft(X,Y,cx,cy,x,y,w);continue
            elif verb=='lineTo':
                if abs(y-Y)<.01:h(min(x,X),y,max(x,X),w);continue
                if abs(x-X)<.01:v(x,min(y,Y),max(y,Y),w);continue
                line(x,y,X,Y,w);continue
        # Folded radicals without a free terminal. Keep the two joints
        # where they are, and give each run its own modest shoulder.
        if 'H' in part:
            body=sk.Path(); pen=body.getPen()
            for cmd,xy in seg:
                if cmd=='lineTo' and abs(pt[1]-xy[0][1])<.01 and abs(pt[0]-xy[0][0])>=16:
                    x,y=pt; span=xy[0][0]-x
                    curve=min(1,abs(span)/48)*(.86 if y<50 else .55)
                    f,g=(.25,1.35) if span>0 else (1.35,.25)
                    pen.curveTo((x+span*.31,y-curve*f),(x+span*.74,y-curve*g),xy[0])
                else:getattr(pen,cmd)(*xy)
                if xy:pt=xy[-1]
            p=body
        p.stroke(w*(.892 if name not in "数多级参中积未最剩云" else .862),sk.LineCap.BUTT_CAP,sk.LineJoin.ROUND_JOIN,2)
        p.convertConicsToQuads(.03)
        merge(p)
def topRen(x=50,t=7,b=38):
    brush((x,t+1.8),(x-6,t+12),(x-20.72,b-4.56),(6.6,b+1),9.1,8.6,4.88-1.48*FLOW)
    brush((x-1.7,t+3),(x+11,t+15),(x+23.63,b-2.28),(94.2,b+.4),8.02,8.82,4.62-1.22*FLOW,.28)
def side(x=22):
    downleft(x+10,8,x+1,32,5.4,48,6.85)
    v(x-2.3,29.5,93.5,6.9,-.7)
def leftmill(x=64):
    downleft(90,10,82,14,x,17,6.5)
    brush((x,15.5),(x+.7,51),(x+1.8,73),(x-13,91),8.22,8.1,4.3)
    h(x,40,96,5.65)
    v((x+96)/2+2,40,93.5,7.15,-.35)


# Reading proof — daily schedule
char('每')
downleft(29,5.5,22,22.4,6,35,6.25)
h(22,16.7,90.3,5.45)
h(4.7,54.55,95.3,5.44)
# pressure at the two folds, restrained drop on the right
detail('M20.62 30.6 C44.31 30.96 64.29 29.72 82.13 29.93 Q84.8 29.86 84.52 32.64 L80.05 81.56 C79.28 90.82 76.84 94.22 67.88 94.22 C61.21 94.22 54.07 92.16 51.39 89.83 C50.12 88.69 48.77 86.65 50.88 86.68 C56.91 87.03 63.99 86.81 67.41 86.63 Q71.16 86.41 71.4 80.7 Q73.87 54.34 75.03 38.65 Q75.16 36.53 73.01 36.51 Q55.73 35.57 29.26 36.6 L26.67 52.85 L17.28 52.85 Z|M17.76 49.65 L27.18 49.65 L23.38 73.53 C43 73.2 73.16 73.08 89.58 72.97 Q91.94 72.88 91.77 75.24 L91.51 78.18 Q91.42 79.57 89.74 79.51 C68.56 78.26 37.54 78.91 16.1 79.3 Q13 79.3 13.85 75.7Z')

brush((41.23,39.99),(46.43,42.22),(51.99,45.43),(56.44,48.33),5.79,5.63,3.94,.22)
brush((39.77,61.02),(43.68,62.61),(49.65,66.17),(54.56,69.18),5.88,5.51,3.91,.2)

char('日')
box(20.4,15.55,79.7,87.4,7.46,5.95)
h(21,50.9,79,5.9,.48*K)

char('时')
box(13.1,17.57,37.91,84.77,6.72,5.74,.36);h(13,51.17,37.3,5.64)
h(46.27,29.81,95.36,5.83);hook(80.24,6.71,93.89,7.18,19.82)
brush((51.71,43.49),(57.84,50.8),(62.34,59.21),(65.89,68.21),8.33,7.39,4.36,.18)

char('刷')
s('M5.7 88Q15 72 15 42V13H56V33H15',6.2)
v(38,37,94,6.1)
v(23,50,84,5.6);h(20.2,51,57.8,5.1);hook(55,51,84,5.6,8.5)
v(69,16,71,6.1);hook(89,6,92,6.6,14)

char('新')
dot(23,6,28,17,7.3);h(7,19,54)
angled(14,24,20,39,5.8,6.8);angled(46,24,39,40,6.8,5.4)
h(5,42,55,5.5);h(6,56,53,5.5);hook(30,43,93,6.5,11)
angled(18,64,7,86,6.3,5.1,-1.8);dot(40,65,49,78,6.5)
leftmill(64)

char('次')
dot(10,14,26,34,7.35);angled(23,52,9,89,5.5,7.8,-1.2)
downleft(53,6.2,45,31.5,31,44,6.57);fill('M46.42 21.04 C59.34 21.33 77.7 19.77 89.27 19.81 Q93.3 19.95 92.04 23.39 Q88.42 33.17 83.35 42.55 Q82.58 43.63 80.48 42.12 Q79.32 41.41 79.85 40 Q83.37 31.62 84.78 25.08 Q67.49 24.92 45.71 26.1 Z')
brush((59,34),(59,59),(50,80),(26,92.8),8.7,9.9,5.2-1.34*FLOW)
brush((61.2,42),(66.8,66),(74,78+4*FLOW),(95,89.7),7.45,9.67,5.14-1.17*FLOW)

char('最')
box(22,11,78,36,6.5,4.9);h(22,23.5,78,4.6)
h(5,46,95,5.1)
v(16,46,84,6.3);v(45,46,94,6.4);h(16,58,45,4.9);h(16,70,45,4.9)
line(5,86,51,80,5.7)
s('M53 57H88Q80 82 51 91',5.8)
s('M58 57Q64 82 95 89',6.3)

char('多')
s('M41 6Q31 21 9 30',6.25)
s('M34 16H79Q53 43 8 50',6.4)
dot(29,24,44,34,6.7)
s('M63 37Q47 56 15 67',6.2)
s('M52 49H90Q64 86 15 91',6.6)
dot(37,61,54,73,7.1)

char('累')
box(17,10,83,37,6.4,4.7);v(50,10,37,6);h(17,23.5,83,4.5)
s('M43 39L19 53L57 51.5',5.25)
s('M71 42Q51 56 16 67L83 64',5.45)
dot(72,54,90,70,6.35)
hook(51,67,94,6.5,13)
s('M32 74Q21 84 6 89',6.2);dot(66,75,92,87,7)

char('积')
line(8,18,44,11,6.2);h(5,37,45,5.6);v(26,15,94,6.6)
s('M25 38Q19 61 5 76',6.2);angled(28,45,44,65,5,6.5,-1.2)
box(53,16,88,59,6.7,5.8)
s('M63 69Q55 83 43 92',6.6);angled(78,68,93,90,6.2,7.4,-1.1)

char('剩')
s('M9 15Q33 14 61 8',5.4);h(5,27,65,5.4);v(35,13,94,6.2)
h(6,43,21,5);v(22,34,60,5.3);line(5,63,24,56,5.5)
s('M47 34V54Q47 59 52 59H62',5.5);line(47,46,63,38,5.2)
s('M33 62Q23 78 6 88',6.15);angled(37,66,63,83,5,6.8,-.7)
twoV()

char('余')
topRen(50,6.4,37.05)
h(27.5,39.6,72.8,5.6);h(9.6,56,91,5.8);hook(50.2,39.6,94,7.1,16.2)
brush((30.71,63.78),(26.13,73.95),(17.29,84.28),(6.53,90.23),8.83,8.22,3.51,-.25)
brush((68.4,64.3),(77.76,69.74),(86.92,79.65),(92.49,88.11),8.24,7.77,3.6,.3)

char('数')
v(30,6,47,6.2);h(5,26,54,5.2)
dot(9,9,18,21,6);angled(50,9,43,21,6.3,5.1)
s('M27 27Q19 39 5 47',5.5);dot(35,31,49,42,5.8)
h(5,59,54,5.4)
s('M27 47L15 72Q34 78 48 88',5.8)
s('M44 59Q39 86 6 92',6.1)
s('M71 6Q65 35 53 50',6.3);h(65,26,96,5.6)
s('M87 26Q84 72 51 92',6.4)
s('M63 34Q66 69 95 90',6.7)

# Training and roster text
char('部')
dot(23,6,29,17,7.5);h(6,19,54,5.5)
angled(14,25,20,41,5.4,6.9);angled(45,25,38,42,6.6,5.4)
h(4,44,55,5.6);box(13,58,47,86,6.5,5.6,4)
v(65,11,94,6.8);detail('M62 10.49 H90.6 Q95.08 10.48 93.27 15.69 Q89 26.94 81.96 39.51 C105.07 63.04 94.92 81.56 77.17 78.33 Q72.69 77.75 71.56 73.28 Q71.21 71.76 72.81 71.96 C91.42 73.99 91.12 58.35 73.69 40.64 C78.16 33.4 82.6 24.39 85.99 17.45 H62Z')

char('队')
fu()
brush((62.84,7.6),(61.72,44.3),(56.8,72.36),(30.9,91.6),8.6,9.0,4.17,-.2)
brush((64,24),(68.77,51.6),(78.18,75.82),(95.05,88.94),7.19,8.3,3.99,.29)

char('中')
box(12,26,88,65,7.2,6,6);v(50,5,95,7.5)

char('所')
s('M5 90Q16 71 16 43V18Q33 16 48 10',6.8)
s('M16 34H44V59H16',6.25)
leftmill(59)

char('有')
h(5,22,95,5.8)
s('M43 6Q32 39 5 57',6.95)
v(28,37,94,6.8);h(25,38,84,5.7);hook(81,38,93,6.8,17)
h(29,54,81,5.3);h(29,70,81,5.3)

char('武')
h(14,15,48,5.6);h(5,33,94,5.9)
v(36,34,81,6.4);h(36,54,55,5.4);v(16,50,84,6.6)
line(5,87,59,77,6.5);dot(72,9,85,22,6.9)
detail('M56 6H63.48 C64.51 44.7 69.56 68.59 84.07 82.18 C87.03 85.06 88.93 83.2 90.68 70.71 Q91.1 68.13 92.67 69.38 L96.13 72.92 Q97 74.05 96.46 76.88 C94.7 93.63 89.04 96.48 81.03 90.17 C63.88 75.45 57.26 44.13 56 6Z')

char('将')
# The left dot and the rising stroke turn in toward the stem.
v(26.58,5.35,94.61,6.72)
brush((7.19,20.8),(10.76,26.14),(14.01,34.4),(18.55,42.13),7.96,7.58,3.86,.27)
brush((4.89,68.85),(12.56,64.19),(20.28,58.35),(26.97,51.8),8.51,7.38,4.76,-.24)
# A longer curved diagonal with a little space after the dot.
brush((61.79,6.24),(56.95,14.86),(47.36,25.06),(35.13,31.71),8.91,7.82,3.78,-.23)
detail('M53.08 15.64 C65.96 15.77 80.12 14.49 88.93 14.63 Q93.62 14.64 92.31 18.82 C86.99 34.89 65.93 45.81 37.1 52.05 Q35.05 52.51 35.18 48.92 C55.57 42.24 76.53 31.95 82.49 20.68 Q66.15 20.31 52.03 21.75 Z')
brush((48.89,24.68),(52.04,28.07),(56.41,30.9),(60.43,33.31),6.51,6.18,3.74,.35)
h(34.55,59.46,96.1,5.29)
hook(79.46,42.37,94.17,6.82,17.53)
brush((45.51,66.73),(49.62,69.67),(55.51,75.84),(59.73,81.45),7.37,6.95,3.79,.25)

char('体')
downleft(29.4,7.7,22,33,4.2,49,6.95)
v(20,30.84,94,7.05,-.45)
h(29.4,26.3,95,5.98);v(61.9,5.8,95,7.06,.27)
brush((58.6,27),(53.5,44),(42,62+2*FLOW),(26.7,76.4),8.2,7.35,4.98-1.41*FLOW)
brush((65,27),(71.6,45),(82.1,61+3*FLOW),(96.7,73.8),7.85,7.87,4.42-1.06*FLOW)
h(42.1,74.7,81.7,5.73)

char('力')
folded(9.1,28.5,84.17,80.94,93.75,32.31,7.37,6.1)
brush((43.4,5.4),(42.7,52),(38+FLOW,72+2*FLOW),(5.1,92.1),9.61,10.5,5.58-1.5*FLOW)

char('全')
topRen();h(25.6,40.4,74.6,5.7);v(50,40.55,87,7);h(18,61,82,5.5);h(8,87,92,6)

char('满')
water();h(31,19,95,5.3);v(49,6,30,6);v(77,6,30,6)
h(29,35,96,5.35);v(35,48,94,6.05)
h(32,49.5,95,5.15);hook(92,49.5,93,6.15,10)
s('M54 35Q54 70 41 83',5.5);angled(52,62,61,74,4.9,5.2)
s('M74 35Q73 69 61 84',5.5);angled(72,61,85,78,4.95,5.55)

char('开')
h(10,15,90,6);h(5,48,95,6.1)
s('M32 15V47Q32 77 9 91',7.1);v(70,15,94,7.2)

char('启')
dot(42,6,55,14,7.6)
s('M7 91Q20 73 20 47V21H86V44H20',6.7)
box(33,59,85,87,6.8,6,4)

char('练')
silk();h(39,21,95,5.5)
s('M61 6L43 52H94',5.9);folded(47,37,69,69,93.36,16.5,6.48,5.82)
s('M52 62Q45 75 35 84',6.3);angled(80,62,94,83,5.7,7.2,-1)

char('兵')
s('M24 62V20Q54 18 78 10',7);h(24,37,90,5.9);v(68,37,62,7)
h(5,62,95,6.2);s('M37 71Q25 83 9 91',6.7);dot(62,72,90,90,7.7)

char('功')
h(7,21,42,6.1);v(25,21,73,7);line(5,79,44,67,6.6)
folded(43,30,91.05,87.23,93.03,21.54,6.48,6.18)
s('M63 6Q63 72 34 91',6.75)

char('能')
s('M27 6L11 29L44 26',6);dot(38,13,51,32,6.9)
v(14,40,94,6.5);h(11,41,47.3,5.5);hook(44,41,93,6.45,12)
h(14,56,44,5);h(14,70,44,5)
upturn(61,6,91.13,46.28,6.69,17.31);line(61,26,90,13,6)
upturn(61,51,91.32,92.39,6.69,18.42);line(61,71,90,56,6.1)

char('未')
h(14,25,86,5.9);h(5,47,95,6.1);v(50,6,95,7.3)
s('M46 47Q29 72 5 84',6.6);s('M54 47Q70 71 95 82',6.8)

char('自')
angled(45,5,38,20,7.4,6.8);box(19,21,81,87,7.15,5.8,4)
h(19,43,81,5.5);h(19,65,81,5.5)

char('动')
# A mild, low left turn on 云.
h(10.36,16.23,46.9,5.56);h(7.42,41.87,50.18,5.67)
detail('M21.18 41.8 L29.66 41.6 C26.41 53.75 20.26 66.63 14.89 77.67 Q27.08 76.85 44.55 75.69 L45.62 81.56 Q30.1 82.45 10.89 84.88 Q7.31 85.39 6.64 82.64 Q5.5 79.68 7.23 77.13 C11.75 68.49 18.85 54.63 21.18 41.8Z')
brush((34.41,54.67),(39.16,63.04),(43.67,74.36),(46.93,84.46),8.11,7.56,4.13,.31)
# A lifted shoulder into a soft return, clear of the tail of the left stroke.
folded(49.59,27.64,89.81,87.51,92.28,22.89,6.87,5.74)
brush((65.87,5.62),(65.43,44.34),(67.27,76.17),(45.69,94.07),8.61,9.39,4.15,-.39)

char('取')
h(4,13,55,5.5);v(15,13,81,6.35);v(44,13,94,6.5)
h(15,34,44,5.4);h(15,55,44,5.4);line(5,83,52,74,6.05)
s('M54 24H90Q86 72 50 91',6.6)
s('M59 24Q62 68 96 89',6.6)

char('消')
water();v(64,6,35,6.6);dot(36,11,50,28,7.3);angled(91,11,78,29,7,5.5)
v(40,35,94,6.7);h(36.6,36,91.4,5.6);hook(88,36,93,6.8,14)
h(40,53,88,5.3);h(40,70,88,5.3)

char('状')
v(28,6,94,6.8);dot(8,17,18,37,7.2);line(6,71,29,52,6.5)
dot(76,9,88,23,7);h(36,36,95,5.9)
s('M65 6Q66 68 36 91',6.9)
s('M66 36Q73 73 95 90',6.8)

char('态')
h(8,20,92,5.6)
s('M49 5Q48 44 7 59',6.45);s('M52 20Q64 46 94 55',6.6)
dot(44,44,57,55,6.4);heart()

char('等')
s('M21 5Q17 17 5 28',5.7);h(16,14,48,5.2);dot(27,15,33,27,5.9)
s('M62 5Q58 16 49 25',5.8);h(58,14,95,5.2);dot(70,15,77,27,6.1)
v(49,26,49,6.6);h(14,34,87,5);h(5,48,95,5.4)
h(9,63,92,5.4);hook(70,47.9,94,6.5,17);dot(24,69,38,83,7)

char('级')
silk()
s('M37 14H81L72 39H91Q81 78 46 91',6.2)
s('M53 14Q53 67 31 91',6.25);s('M53 28Q58 73 95 90',6.55)

# Lining numbers of equal width, cap height + overshoot.
def oval(x,y,rx,ry,w=7.4,t=6.1):
    def ovalpath(a,b):
        k=.568
        return f'M{x} {y-b} C{x+a*k} {y-b} {x+a} {y-b*k} {x+a} {y} C{x+a} {y+b*k} {x+a*k} {y+b} {x} {y+b} C{x-a*k} {y+b} {x-a} {y+b*k} {x-a} {y} C{x-a} {y-b*k} {x-a*k} {y-b} {x} {y-b} Z'
    fill(ovalpath(rx,ry))
    if rx>w and ry>t:erase(ovalpath(rx-w,ry-t))
def point(x,y,r=4.4):oval(x,y,r,r,r,r)
char('0',54)
oval(27,50,22.1,37.6,7.35,6.35)
char('1',54)
fill('M12 27Q21.6 21.6 26.2 14.5H33.4V86Q33.4 87 31 87H25.5V24.7L15 32.4Z')
char('2',54)
fill('M5 31C9 5 48 6 48 31C48 46 38 51 21 68Q14 75 13 80H49V86.5H4.7C4.7 75 11 68 22 58C34 47 40.6 42 40.6 31C40.6 15 16 14 12 32Z')
char('3',54)
fill('M6 28C12 5 47 8 47 30Q47 42 35 48C57 54 53 87.5 27 87.5Q8 87.5 4 69L11 67C16 89 42 83 42 66C42 55 33 51 21 51V45Q39.4 45 39.4 31C39.4 15 17 15 13 30Z')
char('4',54)
v(36,13,86.5,7.1)
fill('M33 13H39L37 19L11 60H51V66.4H3V60Z')
char('5',54)
fill('M10 13.5H46V20.2H16.4L14 42C30 32 49 42 49 62C49 92 10 97 5 71L12 69C16 87 41.5 85 41.5 62C41.5 46 24 39 13 51L6.4 50Z')
char('6',54)
oval(28,63,21.8,24.5,7.3,6.35)
fill('M5.1 54C5.1 24 15 12.4 29 12.4Q44 12.4 48 28L41 30C37 12 12 12 12 53L13 64H6Z')
char('7',54)
fill('M5.1 13.5H48.9V19.1C34.4 46 29 62 26.3 86.5H18.6Q21 55 39.95 20.05H5.1Z')
char('8',54)
oval(27,32,20.1,19.6,7.1,6.25);oval(27,65.8,22.6,21.7,7.4,6.35)
char('9',54)
merge(paths['6'].transform(-1,0,0,-1,54,100))
char('，',100)
fill('M26 82C26 74 39 75 39 84Q39 96 27 101L25 98Q33 92 32 88Q26 88 26 82Z')
char('。',100)
oval(30.7,82,12.2,12.2,4.83,4.83)
char('：',100)
point(34.6,38.5,5.42);point(34.6,82.7,5.42)
char(':',24)
point(12,38,4.55);point(12,81,4.55)
char('.',23)
point(11.5,82.3,4.55)
char('/',38)
line(34,10,4,94,5.7)

# Latin text. The arch is narrower at the joint than at its shoulder.
def arch(x,r,y=57):
    fill(f'M{x} 48C{x+8} 27 {r+3.5} 27 {r+3.5} 52V86.5H{r-3.5}V53C{r-3.5} 34 {x+3} 34 {x+2} {y}Z')
def bowl():
    fill('M12 42C23 24 50 30 50 59Q50 87.6 29 87.6Q18 87.6 12 77L12 68Q17 81.4 28 81.4C47 81.4 48 38.4 28.5 38.4Q18 38.4 12 52Z')
def mirror(c,w,flip=True):
    merge(paths[c].transform(-1,0,0,(-1 if flip else 1),w,(119.8 if flip else 0)))
char('a',51)
fill('M6 45C9 28 43.8 25 43.8 47V75Q43.8 82 46.2 86.5H38.6L37 80Q31 87.6 20 87.6C0 87.6 -1 62 17 57Q23 55 37 53.2V49C37 35 16 35 13 46.8Z')
erase('M37 59Q13 61 12 68C9 88 37 83 37 68Z')
char('b',55)
v(10.5,10,86.5,7.1);bowl()
char('c',48)
fill('M45 47L38 49C33 30 11.6 37 11.6 60C11.6 84 34 89 39 69L46 71Q42 87.6 26 87.6C-3 87.6 -3 32.2 26.6 32.2Q41 32 45 47Z')
char('d',55)
mirror('b',55,False)
char('e',53)
fill('M12 62C12 84 34 88 41 73L47.5 75.2Q42 87.6 27 87.6C-3 87.6 -3 32.2 27 32.2Q49 32.2 48.5 62Z')
erase('M12.1 56.4H41.2C40.5 32.4 14 31.9 12.1 56.4Z')
char('f',32)
fill('M10 86.5V27Q10 6 31 10L30 16.3Q17 14 17 26V86.5Z')
h(1,36.5,30,5.8)
char('g',55)
fill('M42 41V51C37 33 12 32 12 58C12 82 34 85 41 67V76C31 92 4.5 87 4.5 58C4.5 32 28 24 42 41Z|M41 33H48V83C48 105 31 113 8 101L10.5 94C31 105 41 98 41 83Z')
char('h',55)
v(10.5,10,86.5,7.15);arch(12,44.5)
char('i',22)
point(11,17.5,4.5);v(11,33.5,86.5,7.15)
char('j',24)
point(13,17.5,4.5)
fill('M9.4 33.5H16.6V91Q16.6 107 0 106V99.7Q9.4 101 9.4 91Z')
char('k',50)
v(10.5,10,86.5,7.1)
fill('M12 60L36 33.5H45L25.2 55L48 86.5H39L20.6 60L12 69Z')
char('l',25)
fill('M7 10H14.2V74Q14.2 81 21.5 80.6V86.5Q7 88 7 75Z')
char('m',84)
v(10.5,33.5,86.5,7.1);arch(12,42);arch(43,73.5)
char('n',55)
v(10.5,33.5,86.5,7.15);arch(12,44.5)
char('o',55)
oval(27.5,59.9,23,27.7,7.35,6.2)
char('p',55)
v(10.5,33.5,106.5,7.1);bowl()
char('q',55)
mirror('p',55,False)
char('r',35)
v(10.5,33.5,86.5,7)
fill('M13 45Q19 31 33 32.3L32.5 40Q16.8 37 13 63Z')
char('s',46)
fill('M41 38L37 43Q31 38 22 38.3C11 38.3 7 49 18 54L32 59C50 65 44 87.6 23 87.6Q11 87.6 3.3 80L7.2 74.6Q15 81.6 23 81.6C35.6 81.6 40 70 28.4 65.4L15 60.5C-3 54 3 32.2 22.3 32.2Q33 32.2 41 38Z')
char('t',34)
fill('M10 21L17.2 18V71Q17.2 85 30.4 79.3L32 85.2C18 91 10 86 10 73Z')
h(1.5,36.5,31,6.1)
char('u',55)
mirror('n',55)
char('v',48)
fill('M1.5 33.5H9.5L24.5 78L39.3 33.5H47L28 86.5H20.5Z')
char('w',74)
fill('M2 33.5H9.4L20 77L33.4 33.5H41L54 77L65 33.5H72.2L58 86.5H50L37 43L24 86.5H16Z')
char('x',48)
fill('M2 33.5H10.4L24.5 54.3L38.3 33.5H46.5L28.4 59.2L47 86.5H38.7L24 64.2L9.4 86.5H1L20 59.4Z')
char('y',48)
fill('M1.2 33.5H9.5L25 77.5L39.4 33.5H47L26 93Q21 108 5 106L5.8 99.8Q16 101 19.5 91L21 86Z')
char('z',46)
fill('M5 33.5H42V39L12.5 80.5H43V86.5H3V81L33.1 39.5H5Z')

# Capital Latin
char('A',64)
fill('M1 86.5L27.9 13.2H36.2L63 86.5H54.8L32 21.3L9 86.5Z');h(15,61.8,49,6.4)
char('B',62)
fill('M8 13.3H32C57 13.3 63 39.1 44 47.6C66 53.2 62 86.5 35 86.5H8Z')
erase('M15.4 19.8V45.2H30Q48 45.2 48 31.7Q48 19.8 31 19.8Z')
erase('M15.4 51.5V80H34C56 80 58 51.5 32 51.5Z')
char('C',67)
fill('M63 34L55.8 35.8C49.6 8 12 14 12 50.2C12 87 49 91 56.7 62.7L64 64.7C55.4 100.8 4.2 93.1 4.2 50.2C4.2 7.8 54 .3 63 34Z')
char('D',69)
fill('M8 13.3H30C76 13.3 76 86.5 29.5 86.5H8Z')
erase('M15.5 20V79.8H29C66.2 79.8 65.6 20 29.4 20Z')
char('E',58)
v(11.6,13.3,86.5,7.45);h(10,16.6,54,6.6);h(10,48.7,49,6.3);h(10,83.2,55,6.6)
char('F',54)
v(11.6,13.3,86.5,7.45);h(10,16.6,52,6.6);h(11,49,46,6.4)
char('G',72)
fill('M65 32L58 34C49.5 9.3 12 14 12 49.9C12 77 34 88 58.4 76V55H37V48.5H65.6V79.9C43 95 4.3 90 4.3 50C4.3 7 53 0 65 32Z')
char('H',70)
v(11.7,13.3,86.5,7.45);v(58.3,13.3,86.5,7.45);h(11,48.6,58,6.55)
char('I',31)
v(15.5,13.3,86.5,7.45);h(3,16.3,28,6);h(3,83.5,28,6)
char('J',48)
fill('M33 13.3H40.5V65C40.5 94 5 94 1.5 70L8.7 68.6C11.6 85 33 86 33 64Z')
char('K',62)
v(11.7,13.3,86.5,7.45)
fill('M14 52L49.3 13.3H59L29 45L61 86.5H51.5L24 50.5L14 61Z')
char('L',53)
v(11.7,13.3,86.5,7.45);h(11,83.2,51,6.6)
char('M',83)
fill('M8 86.5V13.3H18.7L41.7 76L64.2 13.3H75V86.5H67.9V23L44.9 86.5H38.1L15 23V86.5Z')
char('N',71)
fill('M8 86.5V13.3H16L56 74.7V13.3H63V86.5H55L15 25.2V86.5Z')
char('O',76)
oval(38,49.9,33.6,37.7,7.7,6.65)
char('P',60)
fill('M8 13.3H32C65 13.3 65 58.1 31 58.1H15.5V86.5H8Z')
erase('M15.5 19.7V51.7H31C55 51.7 55 19.7 31 19.7Z')
char('Q',76)
merge(paths['O']);line(43,66,71,94,6.35)
char('R',64)
merge(paths['P']);fill('M28 55H37L62 86.5H52.2Z')
char('S',60)
fill('M54.2 30L47 32Q44 18.5 29 18.5C12 18.5 7 35 22 41.7L41 48C65 56 59 87.7 30 87.7Q8 87.7 3 67L10.4 65Q14 81.3 30 81.3C50 81.3 55 61 37 55L19 48.3C-4 40 3 12 29 12Q49 12 54.2 30Z')
char('T',59)
h(1,16.6,58,6.6);v(29.5,16,86.5,7.55)
char('U',69)
fill('M7 13.3H14.5V59C14.5 88.6 54.5 88.6 54.5 59V13.3H62V59C62 97.2 7 97.2 7 59Z')
char('V',63)
fill('M1 13.3H9.3L31.7 77.1L54.2 13.3H62L35.7 86.5H27.2Z')
char('W',90)
fill('M1.5 13.3H9.5L24.2 76L41.7 13.3H49L66 76L80.8 13.3H88.5L70 86.5H62L45.1 24L28 86.5H20.1Z')
char('X',62)
fill('M2.5 13.3H11.7L31.5 43.4L51 13.3H59.8L35.6 49.1L61 86.5H52L31 54.6L10.1 86.5H1.5L26.7 48.8Z')
char('Y',62)
fill('M1 13.3H9.7L31.5 48.8L53 13.3H61.3L35 55V86.5H27.6V55Z')
char('Z',59)
fill('M5 13.3H55V19L12 80H56V86.5H3V81L46.3 20H5Z')

# Interface signs
char('%',81)
oval(19.7,33.8,15.2,21,5.7,5.45);oval(61.3,66,15.2,21,5.7,5.45);line(65,12,16,87,5.5)
char('+',60)
h(5,54,55,6);v(30,29,79,6)
char('-',35)
h(4,51,31,6.1)
char('=',60)
h(5,43,55,5.5);h(5,64,55,5.5)
char('×',60)
line(10,34,50,74,6);line(10,74,50,34,6)
char('·',33)
point(16.5,51,5)
char(',',24)
fill('M7 78H16V86Q16 97 7 100L5 96Q11 93 11 86.5H7Z')
char(';',24)
merge(paths[',']);point(12,38,4.6)
char('!',28)
point(14,82,4.6);fill('M10 13H18L16.7 66H11.2Z')
char('?',50)
point(24,82,4.7)
fill('M4 32C6 5 46 6 46 31C46 48 27 47 27 66H20.5C20 45 39 44 39 31C39 14 13 15 11 33Z')
char('&',69)
s('M62 89Q0 35 18.4 19.5C33 7 54 23 39 38C28 48 8 50 8 67C8 91 54 93 58 48',6.8)
char('(',32);s('M27 9Q10.5 30.5 10.5 53.25 Q10.5 76 27 100',6.35)
char(')',32);mirror('(',32,False)
char('[',31);s('M27 11H11V97H27',5.9)
char(']',31);mirror('[',31,False)
char('【',100)
fill('M84 4H56V97H84Q53 51 84 4Z')
char('】',100);mirror('【',100,False)
char('（',100);merge(paths['('].transform(1,0,0,1,60,-4))
char('）',100);mirror('（',100,False)
char('、',100);dot(13,68,31,86,8)
char('！',100);merge(paths['!'].transform(1,0,0,1,36,0))
char('？',100);merge(paths['?'].transform(1,0,0,1,20,0))
char('—',100);h(0,50,100,5.2)
char('…',100)
for x in (18,50,82):point(x,50,4.4)
char('“',50)
for x in (12,32):merge(paths[','].transform(-1,0,0,-1,x+10,110))
char('”',50)
for x in (12,32):merge(paths[','].transform(1,0,0,1,x-10,-68))
char("'",19);v(9.5,12,33,6)
char('"',36);v(10,12,33,6);v(26,12,33,6)
char('*',42)
for k in range(5):
    a=k*math.tau/5
    line(21,31,21+17*math.sin(a),31-17*math.cos(a),5.7)
char('_',51);h(0,98,51,5.6)
char('#',65)
line(27,14,16,86,6);line(50,14,39,86,6);h(7,38,62,5.8);h(4,62,59,5.8)
char('$',60);merge(paths['S']);v(30,4,95,4.5)
char('\\',38);mirror('/',38,False)
char('|',27);v(13.5,7,101,5.8)
char('<',58);s('M51 33L10 53L51 73',6)
char('>',58);mirror('<',58,False)
char('^',50);s('M5 50L25 17L45 50',5.9)
char('`',32);dot(5,9,23,23,7.1)
char('~',58);s('M5 55Q13 42 29 52Q44 62 53 49',6)
char('{',38);s('M34 10Q18 9 20 27V42Q20 54 6 54Q20 54 20 68V84Q20 98 34 97',5.8)
char('}',38);mirror('{',38,False)
char('@',92)
oval(43,51,17,22,6.2,5.2)
s('M59 30L57 62C55 83 84 74 84 45C84 -4 7 1 7 54Q7 98 64 88',5.8)

# Additional reading text for the paired title/body specimen
char('任')
side()
s('M87 11Q64 20 35 22',6.9);v(62,18,87,7.1)
h(28,50,96,6.1);h(33,87,92,6)
char('务')
s('M39 6Q29 22 10 32',6.5)
s('M32 16H80Q63 43 6 52',6.45);s('M28 22Q56 44 95 47',6.5)
folded(16,61,80,77.02,93.79,21.81,6.63,5.97);s('M46 49Q42 80 10 91',6.6)
char('参')
s('M41 6L22 24L76 21',5.9);dot(62,9,83,28,6.6)
h(5,36,95,5.5)
s('M45 24Q35 47 6 60',6.45);s('M61 36Q76 53 95 57',6.45)
s('M57 48Q44 58 24 63',5.6);s('M67 58Q49 72 20 77',5.8);s('M79 69Q57 87 17 92',6.3)
char('与')
s('M29 6L22 46H25',6.7);folded(22,46,86.73,82.02,93.25,30.48,6.54,6.44)
h(26,22,91,6.2);h(6,67,69,5.9)
char('奖')
v(29,6,48);dot(8,11,20,23,6.3);line(6,41,28,28,6)
s('M59 6Q53 18 37 26',5.9);s('M54 14H88Q75 39 39 45',5.75);dot(50,22,63,33,6.5)
h(6,59,94)
s('M49 47Q47 80 6 91',6.6);s('M53 59Q63 83 94 90',6.85)
char('励')
s('M54 13H14V44Q14 73 5 90',6.5)
h(16,32,53,5.7);s('M30 33Q30 74 18 89',5.9)
folded(29,51,46.42,44.17,90.06,14.55,5.56,5.67)
folded(56,29,91.61,89.07,93.57,18.88,6.25,6);s('M71 6Q72 73 48 92',6.45)
char('个')
topRen(50,7,47);v(50,36,94,7.4)
char('人')
brush((48.3,6.3),(47.22,45.67),(39.09,73.42),(5.44,90.92),8.92,8.72,3.43,-.38)
brush((50.1,19.7),(56.23,56.17),(71.13,81.79),(95.16,89.52),7.29,8.21,3.67,.39)

char('团')
box(11,13,89,87,6.7,5.6,4);h(20,36,80);hook(60,21,79,6.3,13)
s('M56 37Q43 58 21 69',6.2)
char('经')
silk()
s('M41 15H85Q70 37 37 53',6.4);s('M65 35Q81 42 95 52',6.5)
h(44,60,87,5.7);v(66,60,87,6.9);h(35,87,96,5.9)
char('验')
s('M6 14H35L31 51',6.1);s('M16 25L11 52H14',6.1);folded(11,52,38.78,36.02,93.68,18.17,6.02,5.81)
line(5,74,29,68,6)
s('M41 36Q57 26 66 8H69Q79 25 96 33',6.4)
h(50,38,86,5.5);h(42,87,96,5.8)
angled(47,51,55,77,5.5,6.6,-1);angled(64,48,69,72,5.6,6.6,-1)
angled(89,50,77,86,7,5.7,-1.8)
char('可')
h(6,14,94,6.1);hook(80,13,93,7,20);box(18,35,54,67,6.8,6,5)
char('用')
s('M7 91Q17 75 17 52V13H24',6.9);folded(17,13,86,86,93.52,18.58,6.65,6.35)
v(51,15,92,6.75);h(17,38,86,5.5);h(17,62,86,5.5)
char('训')
dot(13,8,28,21,7.6)
s('M5 37H22V79L35 68',6.5);s('M46 9V48Q46 76 32 92',6.65)
v(67,14,87,6.75);v(89,7,94,7)
char('明')
box(11,18,39,77,6.5,5.8,5);h(11,47,39,5.5)
s('M39 92Q55 76 55 51V13H64',6.65);folded(55,13,89,89,93.59,16.77,6.44,6.27)
h(55,37,89,5.5);h(55,60,89,5.5)
char('说')
dot(12,8,27,22,7.4);s('M5 37H22V80L36 69',6.45)
dot(44,8,55,23.43,7);angled(83,8,72,24.2,7.3,5.3)
box(41,28,87,56,6.35,5.55)
s('M56 57Q55 81 34 92',6.55)
upturn(72,57,92.66,92.45,6.32,18.67)
char('阵')
fu();h(40,23,94,5.65)
s('M64 6L45 53H92',6.2);h(37,71,96,5.7);v(69,35,94,6.7)
char('容')
dot(45,6,51,16,7.2);s('M12 34V20H88V34',6.55)
s('M39 28Q29 39 14 45',6.1);dot(61,29,85,44,6.8)
topRen(50,37,62);box(24,62,76,87,6.75,5.6,4)
char('预')
s('M7 14H40L24 34',6.1);dot(13,24,27,41,6.5)
s('M5 43H43L37 58',5.6);hook(25,44,93,6.3,13)
h(47,13,95,5.5);angled(70,14,65,29,6.9,6.2)
s('M52 73V31H89V73',6.25)
s('M70 41V57Q70 82 43 92',6.45);dot(74,75,94,90,7.2)
char('览')
v(14,10,39,6.4);v(32,6,43,6.65)
s('M56 6Q52 21 41 32',6.3);h(52,18,94,5.45);dot(62,24,75,37,6.9)
s('M23 75V46H77V75',6.6)
s('M49 55Q49 86 7 91',6.7);upturn(56,70,91.5,92.47,6.6,18.13)
char('山')
v(50,7,84,7.3);v(12,29,89,7.2);v(88,29,90,7.2);h(12,83,88,6.3)
char('河')
water();h(30,15,96,5.7);hook(84,15,93,6.7,16);box(38,35,65,67,6.2,5.45,4)
char('万')
h(5,15,95,6.2)
s('M40 16C39 57 29 77 7 91',7.3)
folded(39,39,84,79.97,93.42,28.61,6.71,6.37)
char('里')
box(16,13,84,54,6.8,5.5);v(50,13,88,6.65)
h(16,33,84,5.2);h(12,71,88,5.7);h(6,88,94,5.85)
char('风')
s('M6 91Q19 74 19 46V13H78V48',6.7)
detail('M74.21 43.87 L81.79 43.88 C81.78 62.57 84.13 75.65 87.64 81.2 C89.33 83.83 90.87 81.2 91.72 70.32 Q92.04 68.49 93.48 69.52 L96.39 72.84 Q97.31 74.17 96.96 77.18 C95.44 94.68 88.9 97.58 82.79 88.55 C76.43 79.12 74.24 63.02 74.21 43.87Z')
s('M64 26Q54 58 26 80',6.3);angled(32,30,68,74,5.7,7.35,-1.95)
char('云')
h(14,18,86,6.3);h(5,46,95,6.2)
s('M45 47Q35 66 16 84L82 79',6.9);angled(62,57,87,91,6.2,8,-2.1)
char('再')
h(6,13,94,5.85);v(50,13,68,6.25)
v(19,30,94,6.65);h(16,31,85.3,5.5);hook(82,31,93,6.7,16)
h(19,50,82,5.4);h(4,69,96,5.85)
char('起')
h(9,22,47,5.55);v(29,6,83,6.5);h(5,42,52,5.65);h(30,60,48,5.4)
s('M16 52Q15 76 6 92',6.15)
s('M13 70Q23 88 55 88H95',6.8)
s('M54 15H86V42H58V47',6.35);upturn(58,43,91.02,74.76,6.36,19.37)
char('央')
s('M19 53V24H81V53',6.65);h(5,54,95,6.05)
s('M50 6V36Q50 79 7 92',7);s('M52 54Q64 80 95 90',7)
char('黑')
box(15,10,85,44,6.55,5.2);v(50,10,67,6.2)
dot(25,18,36,36,6.5);angled(75,18,64,36,6.5,5.6)
h(13,55,87,5.2);h(6,68,94,5.55)
angled(21,74,9,93,6,7.4,-1.35);dot(35,76,41,93,6.7);dot(56,76,65,92,6.6);dot(77,74,91,91,7.2)
char('正')
h(9,16,91,6);v(50,16,87,7.2);h(51,49,86,6);v(21,39,88,7);h(5,87,95,6.2)
char('文')
dot(42,6,52,19.25,8);h(5,25,95,6.3)
s('M74 26Q61 75 7 91',7);s('M26 26Q39 75 94 90',7)
char('字')
dot(45,6,52,18,7.8);s('M11 36V21H89V36',6.65)
s('M24 40H76L52 57',5.9);h(6,63,94,5.8);hook(52,55,94,7.2,18)

# More connected copy for the training dialog
char('持')
v(24,6,35);hook(24,24,93,6.6,13);h(5,28,39,5.7);line(5,61,38,48,6.1)
h(45,19,90,5.4);v(67,6,38,6.4);h(40,37,95,5.45);h(39,55,95,5.4)
hook(79,37,93,6.5,14);dot(47,63,59,77,6.9)
char('续')
silk();h(44,16,90,5.2);v(67,6,30,6.5);s('M39 30H92L85 45',5.9)
dot(50,36,62,45,6);dot(41,46,54,56,6)
h(38,64,95,5.5);s('M72 39Q72 83 38 91',6.3);dot(68,72,92,90,7)
char('获')
leaf()
s('M41 31Q29 45 7 54',5.8)
s('M11 31Q37 47 34 78Q34 94 16 89',6.4)
s('M31 55Q20 70 6 77',5.9)
h(43,51,94,5.4);dot(78,31,90,43,6.1)
s('M67 29Q67 75 42 91',6.6);s('M69 51Q75 78 95 90',6.6)
char('得')
s('M29 7Q19 21 6 29',6.4);s('M33 28Q21 47 5 57',6.3);v(21,43,94)
box(45,12,86,40,6.3,4.9);h(45,26,86,4.7)
h(36,51,94,5.25);h(34,65,96,5.2);hook(79,52,94,6.3,12);dot(44,71,56,84,6.8)
char('提')
hook(22,6,93,6.55,12);h(5,28,36,5.5);line(5,61,36,48,6.2)
box(46,12,86,41,6.3,5.1);h(46,26.5,86,4.9)
h(37,53,95,5.45);v(66,53,88,6.6);h(66,70,91,5.35)
s('M47 61Q45 80 33 92',6.1);s('M44 73Q51 91 95 89',6.2)
char('升')
s('M10 22Q37 18 52 10',6.6);s('M34 17V48Q34 77 9 92',7.1)
h(5,48,95,6.1);v(71,6,94,7.2)
char('已')
s('M14 16H81V52',6.95);h(19,44,81,6.3)
upturn(19,36,89.26,91.68,7.29,23.56)
char('上')
v(45,7,86,7.6);h(46,37,85,6.2);h(6,86,94,6.3)
char('限')
fu()
box(48,13,87,50,6.2,5.4);h(48,31,87,5.1)
s('M48 50V88L65 81',6.4);s('M63 50Q71 79 94 90',6.55);line(91,57,72,70,6)
char('迁')
dot(10,9,27,24,7.6)
s('M5 43H23V77L9 91',6.85)
s('M22 77Q37 89 57 88H95',6.55)
s('M88 10Q69 17 38 19',6.4)
v(63,16,80,6.9);h(33,43,95,5.8)
char('城')
v(19,7,76);h(5,34,35,5.55);line(5,83,33,69,6.2)
s('M29 91Q42 76 42 50V26H94',6.4)
folded(42,46,58,56.62,77.08,11.22,5.51,5.31)
detail('M62.43 6.31 L69.54 5.97 C70.82 45.13 75.74 69.78 85.22 81.79 Q89.17 88.36 90.36 73.28 Q90.49 71.17 91.99 72.21 L95.6 75.54 C94.93 91.12 89.78 97.28 82.98 90.13 C68.71 74.92 63.31 41.19 62.43 6.31Z')
s('M88 39Q79 76 54 91',6.25);dot(77,8,88,18,6.6)


# Extra characters for the announcement specimen
char('各')
downleft(39,6,30.4,22.4,9.9,33.5,6.32)
fill('M32.03 13.13 C47.75 13 61.74 11.64 77.51 11.74 Q83.71 11.56 80.79 16.55 C67.53 38.85 34.67 49.42 5.28 55.07 Q2.71 55.55 3.56 52.02 C34.31 44.11 61.82 31.59 71.97 17.07 C60.61 16.38 43.25 17.64 30.84 18.3 Z')
brush((28.5,22.1),(49,40),(71,45+2*FLOW),(95.8,48.85),7.43,7.4,4.44-FLOW)
box(21.3,60.3,79,90,7.05,5.9)
char('位')
side(22);dot(58,6.5,66,21.4,7.4)
h(31,25.3,93.4,5.8)
brush((40,34),(46.4,48.4),(48.7,60),(51.7,77.7),8.3,7.47,5.23-1.42*FLOW)
downleft(83.6,34,77.2,61,67.2,87.6,6.82)
h(27.7,87.9,95.3,6.05)
char('主')
dot(44,6,54.3,20.4,8.51)
h(10.6,26.2,89.8,5.86)
h(15.7,55.1,84.4,5.89)
v(50.6,26,87.7,7.72,-.27)
h(5.4,88.6,94.9,6.06)
char('公')
brush((35.8,7.7),(29.5,26.8),(19,42+FLOW),(4.5,53.7),8.88,7.85,4.27-1.3*FLOW)
brush((63.7,7.3),(69,24),(80,40.7+FLOW),(95.8,49.6),8.5,7.94,4.36-1.28*FLOW)
detail(f'M44.7 41.2 L53.4 44.1 Q41.5 67.3 24.6 85.3 L75.8 {80.3-K} L79.5 86 L17.3 92 Q13 92.8 12.5 86.4 Q29.8 69.7 44.7 41.2Z')
brush((62.2,59.4),(70.1,68),(79.2,80.7),(85.5,93.5),8.2,8.1,4.57-1.27*FLOW)
char('活')
water()
brush((89.18,10.98),(77.54,13.58),(56.49,16.17),(33.56,16.49),8.06,7.92,4.61,-.26)
v(62.63,15.55,59.22,6.93)
h(29.41,38.22,95.48,5.7)
box(40.33,58.7,85.73,88.34,6.96,5.7)

char('介')
topRen(50,5.6,45.5)
brush((35,40),(35,67),(34.6,81+FLOW),(12.6,93.1),8.8,9.8,5.15-1.31*FLOW)
v(68.1,39.6,94,7.12)
char('绍')
silk()
folded(42.25,15.12,88.14,86.91,47.51,19.93,6.54,5.48)
brush((61.49,15.95),(60.17,32.44),(53.86,43.52),(38.43,52.77),8.2,8.7,4.1,-.3)
box(46.29,59.37,86.96,89.27,6.65,5.49)

char('间')
brush((15.4,6.51),(19.09,10.72),(24.93,16.71),(28.73,22.28),7.68,7.3,4.33,.31)
v(13.02,23.34,94.52,6.74)
h(34.37,13.42,90.55,5.73);hook(86.69,11.08,94.31,6.68,16.63)
box(33.65,32.97,66.38,76.98,6.18,5.33);h(34,54.97,66.54,5.18)

char('一')
h(4.5,51.8,95.5,6.53)
char('七')
line(5,45.4,94.6,34.9,6.54)
upturn(40.5,6,89.54,91.68,6.95,25.37)
char('三')
h(12.9,18,87.1,6.08);h(17.8,49.6,82.6,5.89);h(5.5,84,94.5,6.15)
char('国')
box(13.7,13.4,86.4,89.2,6.96,5.95)
h(25,28.6,75,5.4);v(49.5,28,73,6.25)
h(27.5,49.8,72.6,5.43);h(24.1,73.6,76.3,5.57);dot(60.6,56.5,69.6,67,5.75)
char('天')
h(11,16.2,89.4,5.88);h(5.9,43.1,94,6.11)
brush((49,16),(49,60),(41.1,75.4+2*FLOW),(5.6,91.3),9.18,8.85,4.8-1.31*FLOW)
brush((52,44.5),(60,69),(72,80+2*FLOW),(94,90.4),7.8,7.85,4.43-1.2*FLOW)
char('下')
h(5,14.6,94.8,6.34);v(47,15,94,7.25)
brush((54,36.6),(68.2,44.4),(79.6,53.2),(91.4,62.6),7.69,7.55,4.83-1.39*FLOW)
char('长')
detail('M23.53 6.27 Q28 5.6 32.37 6.35 L32.14 83.4 Q44.51 79.48 56.45 74.39 Q58.63 74.01 58.25 78.22 Q46.53 85.39 29.58 92.18 Q23.2 94.49 23.49 89.44Z')
brush((83.34,12.97),(72.6,21.99),(55.19,30.48),(40.55,35.28),8.77,8.01,4.18,-.31)
h(5.5,49.12,94.85,5.97)
brush((52.12,50.04),(62.11,69.51),(78.12,83.06),(95.48,88.45),8.26,8.98,4.13,.32)

char('江')
water();h(36,17.7,90.5,5.91);v(63,18,85,7.5,-.51);h(28.4,86,95.8,6.12)
char('水')
hook(50.2,5.9,94,7.27,16.1)
s('M6 31H36Q28 70 4.4 82.1',6.57)
downleft(89.4,18.7,76.5,35.4,59.4,46.4,6.81)
brush((52,21),(61.1,55.7),(77,73+3*FLOW),(95.5,80.5),7.74,9.1,4.87-1.15*FLOW)
char('登')
s('M11.2 12H42 Q31 34 5.2 46.1',6.2)
dot(9,20,22.8,31,6.7);h(30.6,38.8,70,5.12)
downleft(74.2,7.6,68.3,14,60.7,18.4,5.6)
downleft(89.2,16.7,83.1,23.5,74.3,28,5.55)
brush((53.1,8.1),(61,23.4),(77.6,36+FLOW),(95.4,40.7),7.26,7.98,4.75-FLOW)
box(24,51.4,76.8,68.6,6.12,5.16)
dot(30,74,36.2,87.7,6.73);angled(70.7,74,63,88,6.69,5.1);h(6.8,89.8,93.1,5.45)
char('录')
h(19.5,12,79,5.36);v(76.2,10,40.7,6.6);h(21.3,26.5,76.5,5.24);h(5.8,41.6,94,5.44)
hook(50,41,94,6.73,16.8)
dot(14.1,49.5,29.8,61.6,6.67)
line(5.6,84.5,48.01,64.11,5.94)
downleft(86,48.7,79.2,56.1,65.4,63.5,6.1)
brush((52.2,48),(63.2,68),(79,77.5+2*FLOW),(95.4,81.7),7,8.1,4.57-FLOW)

char('角')
downleft(35.6,6.4,24,25,5.5,35,6.34)
s('M29.4 13.2H67L54 30.6',5.75)
h(17.8,31.1,86.5,5.55)
brush((21,29.2),(21,61.4),(21.5,80.2),(6.7,92.6),7.99,8.58,4.72-FLOW)
hook(83.1,28.81,94,6.72,15.4)
h(20,50.3,82,5.4);h(17,69.1,82,5.35)
v(52.2,31.7,92.2,6.35)
char('色')
downleft(34.13,5.81,24.91,25.34,5.46,38.24,6.23)
detail('M27.76 14.23 L66.96 14.01 Q71.42 14.18 69.22 18.77 L56.04 37.36 L47.46 37.38 Q54.77 28.06 59.33 20.03 L25.81 20.17Z')
box(20.13,35.51,84.27,61.91,6.57,5.63)
v(52.32,35.3,62.4,6.39)
upturn(20.14,56.37,90.05,93.06,6.6,22.02)

char('创')
downleft(34.86,6.13,23.36,26.39,4.67,37.92,6.17)
brush((32.92,10.15),(40.42,16.63),(52.37,27.14),(61.35,34.32),7.12,7.27,4.21,.33)
h(16.43,41.12,54.33,5.48)
hook(50.44,38.12,67.82,6.17,14.35)
upturn(19.17,39.47,56.3,92.54,6.43,17.91)
v(69.42,16.91,71.3,6.13);hook(89.81,5.7,94.44,6.58,15.4)

char('建')
detail('M5.7 12.1 L26.65 11.95 Q30.71 11.8 29.05 16.18 L15.44 40.12 L29.82 39.94 C29.02 63.85 23.77 81.23 6.26 94.59 Q3.18 95.04 3.41 91.13 C16.12 77.72 21.06 60.98 21.46 45.81 L7.67 45.94 Q3.77 46.26 5.96 41.84 L19.89 17.99 H5.74Z')
brush((9.24,53.24),(16.02,89.43),(51.44,90.34),(95.43,89.83),7.67,8.2,5.26,-.29)
h(38.56,16.64,83.99,5.12,join=True);v(83.74,14.49,46.61,6.33);h(29.15,30.47,95.32,5.27)
h(38.08,44.62,84.65,5.08,join=True);h(36.69,58.35,89.43,5.16);h(32.56,71.86,94.85,5.26)
v(61.57,5.46,82.62,6.21)

char('后')
brush((85,10.42),(68.12,14.17),(40.09,16.76),(16.73,17.56),8.17,8.6,5.45,-.19)
brush((20.46,15.87),(20.2,52.3),(20,75.2),(5.4,92.2),8.43,9.21,4.81-FLOW)
h(19.6,37.5,95.3,5.89);box(36.2,56.94,84.7,89.1,6.85,5.96)

char('游')
dot(7.8,10,20.4,20.8,6.55);dot(4.2,34.5,16.8,45.5,6.76)
angled(18.8,56.8,7,90.2,5.34,7.52,-1.32)
dot(33.3,6.4,41.6,18.62,6.8);h(23,23.8,56.6,5.48)
brush((33.7,24.2),(33.7,64.8),(31,78),(20,91.5),7.12,7.75,4.22-.68*FLOW)
folded(33,43,50.07,47.92,92.54,13.92,5.77,5.69)
downleft(69.7,5.8,64.3,27.3,54.2,36.3,5.73);h(65.4,20.3,95.3,5.41)
s('M59 37.7H91L77.6 54.8',5.68)
hook(77.5,52.5,93.4,6.26,11.6);h(55.3,62,96.5,5.48)
char('戏')
s('M4.5 20.6H39Q34.5 68 5.2 90',6.32)
brush((8,35.8),(19.3,44.2),(36,62.7),(43.7,77.2),7.63,7.38,4.38-FLOW)
line(43.6,36.7,94.4,28.4,6.62);dot(71.3,8.6,86.4,21.4,6.45)
detail('M53.96 5.9 H61.64 C62.58 42.37 67.92 67.11 82.8 82.17 Q88.59 88.18 89.57 71.46 Q89.81 69.48 91.35 70.51 L95.67 74.01 C94.64 92.58 89.05 96.79 80.13 90.55 C61.4 73.41 55 40.97 53.96 5.9Z')
downleft(87.6,40.2,74.6,73.6,38.7,90.1,6.4)

# The three neighbours of 将 in the announcement.
char('名')
# Open the lower left, keep the long curve flowing past the mouth.
brush((43.23,6.68),(38.18,17.93),(26.74,27.78),(10.19,36.26),8.83,8.18,4.1,-.14)
detail('M36.61 16.94 C51.43 16.83 69.62 15.33 78.59 15.81 Q83.47 15.89 81.58 19.91 C70.65 43.61 39.41 60.36 6.95 66.41 Q4.51 66.64 4.92 62.18 C37.46 52.63 61.55 36.65 70.24 22.04 Q51.67 21.56 35.37 23.1Z')
brush((28.35,29.39),(33.34,32.61),(37.15,36.04),(41.84,40.07),7.52,7.28,4.33,.2)
box(30.67,58.39,85.54,89.36,7.03,5.67)

char('孙')
# The rising stroke must stop short of the other component, even at text sizes.
detail('M5.91 13.65 Q22.7 13.01 39.3 12.52 Q43.29 12.47 41.34 16.68 C37.86 24.16 30.62 32.99 24.21 38.22 L20.29 34.77 Q27.94 26.04 31.63 18.94 Q18.47 18.58 6.03 20.03 Q4.64 20.11 4.9 18.35 L5.43 14.06Z')
hook(23.58,33.24,93.78,6.45,14.88)
brush((3.92,55.82),(16.12,52.97),(27.41,48.95),(36.79,45.39),7.67,7.15,4.57,-.29)
hook(66.67,6.27,94.18,6.89,18.17)
brush((52.18,28.65),(50.22,46.2),(44.09,61.81),(35.43,74.34),8.6,8.63,4.13,-.19)
brush((82.03,29.09),(87.64,40.3),(92.83,57.27),(95.09,73.09),8.28,8.33,4.53,.18)

char('策')
downleft(23.42,5.3,17.38,20.46,4.89,30.65,5.73)
h(16.41,16.28,47.63,5.1);dot(26.56,18.03,32.17,30.54,5.95)
downleft(64.02,5.37,58.82,20.57,48.26,27.88,5.72)
h(58.34,16.26,94.93,5.08);dot(73.39,18.31,79.87,30.31,5.89)
h(6.54,37.95,93.73,5.17)
v(49.83,28.54,94.72,6.54)
v(17.56,49.19,70.28,6.17)
h(14.21,51.97,85.49,5.18)
folded(None,51.95,82.19,82.04,69.88,13.84,5.97,5.18)
brush((47.37,61.4),(38.26,73.87),(23.98,84.17),(5.48,90.38),7.68,8.15,3.95,-.22)
brush((52.39,61.42),(61.16,73.88),(77.89,83.51),(94.63,88.21),7.4,8.08,3.79,.22)

# Optical alignment in mixed Chinese/English text. Figures occupy a fixed cell.
for c in '0123456789':
    paths[c]=paths[c].transform(1.052,0,0,.986,1.59,2.65)
    advs[c]=600
for c in list(paths):
    if 0x4e00<=ord(c)<=0x9fff:
        paths[c]=paths[c].transform(1,0,0,1,0,1.25)
    if c.isascii() and c.isalpha():
        # Constrain descenders without moving the top of the x-height.
        sy=.977 if c in 'gy' else 1
        paths[c]=paths[c].transform(1.017,0,0,sy,.48,1.54+(1-sy)*33.5)
        advs[c]=round(advs[c]*1.017+10)
    elif c in {'-','+','%','/'}:
        paths[c]=paths[c].transform(1,0,0,1,1.5,1.5)
        advs[c]+=30

def build():
    fb=FontBuilder(1000,isTTF=True)
    u={ord(c):f'uni{ord(c):04X}' for c in paths}
    fb.setupGlyphOrder(['.notdef','space','uni3000',*u.values()])
    fb.setupCharacterMap({32:'space',0x3000:'uni3000',**u})
    pen=TTGlyphPen(None)
    parse_path('M120 0V700H880V0Z M165 45H835V655H165Z',pen)
    glyphs={'.notdef':pen.glyph(),'space':TTGlyphPen(None).glyph(),'uni3000':TTGlyphPen(None).glyph()}
    metrics={'.notdef':(1000,120),'space':(258,0),'uni3000':(1000,0)}
    for code,gname in u.items():
        c=chr(code)
        shape=paths[c]
        pen=TTGlyphPen(None)
        shape.draw(TransformPen(Cu2QuPen(pen,.58),(10,0,0,-10,0,870)))
        g=pen.glyph()
        glyphs[gname]=g
        metrics[gname]=advs[c],min(x for x,y in g.coordinates)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=885,descent=-215)
    family='Weiyang Shuhei 11 Heng'
    zh='未央书黑试字11 衡'
    ps='WeiyangShuhei11-Heng'
    fb.setupNameTable(dict(familyName={'en':family,'zh':zh},styleName='Regular',uniqueFontIdentifier=ps+' 0.92',fullName=family+' Regular',psName=ps,version='Version 0.92'))
    fb.setupOS2(sTypoAscender=885,sTypoDescender=-215,sTypoLineGap=0,usWinAscent=885,usWinDescent=215,usWeightClass=400,fsSelection=0xC0,version=4,sxHeight=530,sCapHeight=735)
    fb.setupPost();fb.setupMaxp()
    pairs={'AV':-56,'AW':-39,'Ay':-35,'AT':-45,'FA':-35,'LT':-48,'LV':-56,'LY':-64,'Lv':-30,'Pa':-20,'TA':-48,'To':-60,'Te':-54,'Ty':-42,'Ta':-63,'Tr':-39,'Tu':-41,'Ti':-9,'Ve':-37,'Vo':-37,'Va':-40,'WA':-35,'Wa':-35,'Wo':-26,'YA':-57,'Yo':-52,'Ya':-55,'Yu':-50,'We':-32,'Fo':-19,'v.':-36,'r.':-26,'P.':-35,'y.':-32,'A.':10}
    fea=''.join(f'pos {u[ord(a)]} {u[ord(b)]} {n};\n' for (a,b),n in pairs.items() if a in paths and b in paths)
    features='languagesystem DFLT dflt; languagesystem latn dflt; languagesystem hani dflt;\n'
    if fea:features+='feature kern {\n'+fea+'} kern;\n'
    features+='feature palt {\n'
    for c,shift,adjust in [('，',-5,-393),('。',0,-398),('、',0,-500),('：',-42,-382),('！',-205,-410),('？',-85,-230),('（',-350,-350),('）',0,-350),('【',-245,-245),('】',0,-245)]:
        features+=f'pos {u[ord(c)]} <{shift} 0 {adjust} 0>;\n'
    features+='} palt;\n'
    addOpenTypeFeaturesFromString(fb.font,features)
    fb.font['head'].fontRevision=.92
    save_font(fb.font, ps)
    print('glyphs excluding space',len(paths),'Han count',sum(0x4e00<=ord(k)<=0x9fff for k in paths))
    print('check bearings',[(hex(ord(k)),p.bounds) for k,p in paths.items() if p.bounds[0]<0 or p.bounds[2]*10>advs[k] or p.bounds[3]>108.5 or p.bounds[1]<-1.5])
if __name__=='__main__':
    build()
