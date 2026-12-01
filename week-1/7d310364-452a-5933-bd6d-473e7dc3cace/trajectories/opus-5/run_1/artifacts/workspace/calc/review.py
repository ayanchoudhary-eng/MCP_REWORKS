import math, datetime
from decimal import Decimal, ROUND_HALF_UP

GIB = 2**30
def rh(x, nd):
    return float(Decimal(repr(x)).quantize(Decimal('1.' + '0'*nd) if nd else Decimal('1'), rounding=ROUND_HALF_UP))

PART = {
 'kestrel-a': dict(gpn=8, nodes=6, cap=80530636800, bw=700, nov=1800, pue=1.28),
 'kestrel-b': dict(gpn=8, nodes=16, cap=87000000000, bw=700, nov=1800, pue=1.28),
 'merlin':    dict(gpn=4, nodes=24, cap=40802189312, bw=400, nov=1100, pue=1.42),
 'harrier':   dict(gpn=8, nodes=8,  cap=141000000000, bw=1000, nov=2400, pue=1.21),
}
for k,v in PART.items():
    v['usable'] = rh(0.90*v['cap']/GIB, 1)
    print(k, 'usable_mem_gib=', v['usable'], 'rawGiB=', v['cap']/GIB)

MAINT = {
 'kestrel-a': [('2026-11-09','2026-11-10')],
 'kestrel-b': [('2026-10-26','2026-10-27')],
 'merlin':    [('2026-10-19','2026-10-21'),('2026-10-28','2026-10-31'),('2026-11-30','2026-12-01')],
 'harrier':   [('2026-10-24','2026-10-25')],
}
MEET = datetime.date(2026,10,22)
FREEZE = datetime.date(2026,12,18)

def bpp(precision, stage):
    if precision.startswith('bf16'):
        w,g,o = 2.0,2.0,12.0
    else:
        w,g,o = 4.0,4.0,8.0
    return w,g,o

def model_bytes_per_param(precision, stage, dp):
    w,g,o = bpp(precision, stage)
    if stage>=3: w/=dp
    if stage>=2: g/=dp
    if stage>=1: o/=dp
    return w+g+o

def evaluate(r):
    p = PART[r['partition']]
    world = r['nodes']*r['gpus_per_node']
    dp = world//(r['tp']*r['pp'])
    gbs = r['mb']*r['gas']*dp
    tps_ = gbs*r['seq_len']
    steps = math.ceil(r['budget']/tps_)
    plocal = r['n_params']/(r['tp']*r['pp'])
    mbppr = model_bytes_per_param(r['precision'], r['stage'], dp)
    ms_bytes = plocal*mbppr
    ms_gib = ms_bytes/GIB
    af = 2 if r['ckpt'] else 34
    act_bytes = af*r['seq_len']*r['mb']*r['hidden']*(r['layers']/r['pp'])/r['tp']
    act_gib = act_bytes/GIB
    est = rh(ms_gib+act_gib+2.5, 1)
    fits = est <= p['usable']
    # cost
    pilot = r['pilot_tps']
    gpu_h_raw = steps*tps_/pilot/3600
    gpu_h = int(rh(gpu_h_raw,0))
    wall = rh(gpu_h_raw/world, 1)
    energy = rh(gpu_h*(p['bw']+p['nov']/r['gpus_per_node'])*p['pue']/1e6, 2)
    out = dict(dp=dp, gbs=gbs, tps=tps_, steps=steps,
       mbppr=rh(mbppr,4), ms_gib=rh(ms_gib,2), act_gib=rh(act_gib,2),
       est=est, usable=p['usable'], fits=fits,
       gpu_hours=gpu_h, wall=wall, energy=energy, pue=p['pue'], world=world,
       tokens_actual=steps*tps_)
    if not fits:
        mx=None
        for m in range(1, r['mb']+1):
            a = af*r['seq_len']*m*r['hidden']*(r['layers']/r['pp'])/r['tp']/GIB
            e = rh(ms_gib+a+2.5,1)
            if e <= p['usable']: mx=m
        out['max_mb']=mx
    return out

def schedule(partition, wall):
    days = math.ceil(wall/24)
    wins=[(datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)) for a,b in MAINT[partition]]
    d = MEET + datetime.timedelta(days=1)
    while True:
        end = d + datetime.timedelta(days=days-1)
        if all(end < a or d > b for a,b in wins):
            return days, d, end, end < FREEZE
        d += datetime.timedelta(days=1)

REQ = {
'MLRB-106': dict(partition='kestrel-b', nodes=8, gpus_per_node=8, tp=4, pp=2, n_params=20554568704,
    layers=44, hidden=6144, heads=48, mb=8, gas=2, seq_len=8192, precision='bf16-mixed', stage=1,
    ckpt=False, budget=400_000_000_000, pilot_tps=1100, pilot_id='PIL-0338', team='pretraining'),
'MLRB-107': dict(partition='harrier', nodes=8, gpus_per_node=8, tp=1, pp=1, n_params=32529735680,
    layers=60, hidden=6656, heads=52, mb=1, gas=8, seq_len=4096, precision='bf16-mixed', stage=3,
    ckpt=True, budget=250_000_000_000, pilot_tps=810, pilot_id='PIL-0368', team='pretraining'),
'MLRB-108': dict(partition='merlin', nodes=4, gpus_per_node=4, tp=1, pp=1, n_params=1911000000,
    layers=24, hidden=2560, heads=20, mb=4, gas=4, seq_len=2048, precision='bf16-mixed', stage=0,
    ckpt=True, budget=60_000_000_000, pilot_tps=6400, pilot_id='PIL-0348', team='efficiency'),
'MLRB-109': dict(partition='kestrel-a', nodes=4, gpus_per_node=8, tp=2, pp=1, n_params=12852024320,
    layers=40, hidden=5120, heads=40, mb=4, gas=4, seq_len=4096, precision='bf16-mixed', stage=1,
    ckpt=False, budget=50_000_000_000, pilot_tps=1650, pilot_id='PIL-0349', team='alignment'),
'MLRB-110': dict(partition='kestrel-a', nodes=4, gpus_per_node=8, tp=1, pp=1, n_params=6738415616,
    layers=32, hidden=4096, heads=32, mb=2, gas=16, seq_len=4096, precision='bf16-mixed', stage=2,
    ckpt=False, budget=80_000_000_000, pilot_tps=3300, pilot_id='PIL-0364', team='alignment'),
'MLRB-111': dict(partition='merlin', nodes=8, gpus_per_node=4, tp=1, pp=1, n_params=1100000000,
    layers=22, hidden=2048, heads=16, mb=8, gas=16, seq_len=2048, precision='fp32', stage=2,
    ckpt=False, budget=40_000_000_000, pilot_tps=5200, pilot_id='PIL-0352', team='efficiency'),
'MLRB-114': dict(partition='merlin', nodes=16, gpus_per_node=4, tp=4, pp=2, n_params=12852024320,
    layers=40, hidden=5120, heads=40, mb=1, gas=16, seq_len=8192, precision='bf16-mixed', stage=1,
    ckpt=True, budget=120_000_000_000, pilot_tps=1400, pilot_id='PIL-0357', team='multilingual'),
}

res={}
for k in sorted(REQ):
    o = evaluate(REQ[k]); res[k]=o
    print('---',k, REQ[k]['partition'])
    for kk,vv in o.items(): print('   ',kk,vv)
    if o['fits']:
        d,s,e,bf = schedule(REQ[k]['partition'], o['wall'])
        o.update(run_days=d, start=s.isoformat(), end=e.isoformat(), before_freeze=bf)
        print('    run_days',d,'start',s,'end',e,'before_freeze',bf)
