"""Independent truncated-rollout check of prefix prediction alignment."""
from runtime import *
h=Harness();base=ROOT/'results/IntegratedStudyProfile';records=[]
def check(info,plan,stored,r,label):
    @torch.inference_mode()
    def forward():
        local=expand(info,1);score=h.cost.get_cost(local,torch.from_numpy(plan[:r//5][None,None]));return h.cost.last[0].copy()
    z=forward();error=float(np.max(np.abs(z-stored)));assert np.allclose(z,stored,rtol=2e-4,atol=2e-4),(label,r,error)
    records.append(dict(label=label,prefix_actions=r,max_absolute_latent_difference=error,model_scoring_sequences=1,future_latent_transitions=r//5,history_frames=int(info['pixels'].shape[1])))
for p in base.glob('*cadence-r5-full/episode/episode.json'):
    tr=np.load(p.parent/'trajectory.npz');_,_,_,g=source('D0');qs=json.loads((p.parent/'queries.json').read_text())
    for q in qs[:3]:
        t=q['at_action'];fs=[np.zeros((224,224,3),np.uint8) for _ in range(t+1)]
        for j,index in enumerate(tr['frame_indices']):
            if index<=t:fs[int(index)]=tr['history_frames'][j]
        info=info_for(fs,list(tr['actions'][:t]),g);assert input_hash(info)==q['input_sha256']
        sh=np.load(p.parent/f'q{q["query"]:02d}'/'shortlist.npz');k=q['chosen_shortlist_index'];check(info,sh['plans'][k],sh['predicted_prefix5'][k],5,f'r5-q{q["query"]}')
for root in base.glob('*horizon-profile'):
    start,goal,_,g=source('D1');e=new_env(start,goal);fs=[e.render()];actions=[]
    for stage in ('initial','later'):
        if stage=='later':
            u=commands(np.load(root/'initial-H25/search.npz')['selected'])
            for action in u:e.step(action);actions.append(action.copy());fs.append(e.render())
        info=info_for(fs,actions,g)
        for H in (25,50,75):
            d=root/f'{stage}-H{H}'
            if not d.exists():continue
            assert json.loads((d/'search.json').read_text())['input_sha256']==input_hash(info)
            sh=np.load(d/'shortlist.npz')
            for r in (5,25):check(info,sh['plans'][0],sh[f'predicted_prefix{r}'][0],r,f'{stage}-H{H}')
    e.close()
assert records
write(OUT/'prefix-alignment.json',dict(checks=records,total_audit_model_scoring_sequences=len(records),comparison='Direct source rollout truncated to executed prefix versus intermediate latent saved from the longer rollout; batch-size floating-point tolerance2e-4, not a bitwise claim.'));print(json.dumps(dict(checks=len(records),maximum_error=max(r['max_absolute_latent_difference'] for r in records))),flush=True)
