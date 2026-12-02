"""Evaluator-only native goals and matched finite-shortlist comparisons."""
import numpy as np
from scipy.stats import spearmanr
from calibration import select
METHODS=('NGC-best','pointwise','pointwise-upper','relative-regret')

def native(states,goal):
    states=np.asarray(states,dtype=np.float64);goal=np.asarray(goal,dtype=np.float64)
    position=np.linalg.norm(states[...,:4]-goal[:4],axis=-1)
    angle=np.abs((states[...,4]-goal[4]+np.pi)%(2*np.pi)-np.pi)
    margin=np.maximum(position/20,angle/(np.pi/9))
    assert np.array_equal(margin<1,(position<20)&(angle<np.pi/9))
    return position,angle,margin

def pool(artifact,features,predicted,best,actual,pred_latents,actual_latents,traces,flags,goal,physical):
    chosen,s=select(artifact,features,predicted);chosen['NGC-best']=int(best)
    pos,angle,M=native(traces,goal);assert np.array_equal(M[:,1:]<1,flags)
    terminal=M[:,-1];minimum=M.min(1);mask=~np.eye(len(actual),dtype=bool)
    pe=abs(actual-s['point']);re=abs((actual[:,None]-actual[None,:])-(s['relative'][:,None]-s['relative'][None,:]))
    pr=float(artifact['point_q'])*s['point_scale'];rr=float(artifact['relative_q'])*s['pair_scale']
    coverage=dict(point_context=bool(np.all(pe<=pr+1e-9)),relative_context=bool(np.all(re[mask]<=rr[mask]+1e-9)),point_marginal_fraction=float(np.mean(pe<=pr+1e-9)),pair_marginal_fraction=float(np.mean(re[mask]<=rr[mask]+1e-9)),maximum_point_score=float((pe/s['point_scale']).max()),maximum_relative_score=float((re[mask]/s['pair_scale'][mask]).max()))
    ii,jj=np.triu_indices(len(actual),1);different=actual[ii]!=actual[jj];span=max(float(np.ptp(actual)),1e-8)
    def one(name,i,decision_scores,mean_scores):
        order=np.argsort(decision_scores,kind='stable');hits=np.flatnonzero(M[i]<1)
        return dict(method=name,index=int(i),terminal_margin=float(terminal[i]),minimum_margin=float(minimum[i]),position_error=float(pos[i,-1]),angular_error=float(angle[i,-1]),any_native_hit=bool(len(hits)),first_hit=int(hits[0]) if len(hits) else None,physical_proxy=float(physical[i]),latent_regret=float(actual[i]-actual.min()),realized_ngc=float(actual[i]),predicted_ngc=float(predicted[i]),prediction_error=float(np.linalg.norm(pred_latents[i]-actual_latents[i])),candidate_mean_score_sign_accuracy=float(np.mean(np.sign(mean_scores[ii]-mean_scores[jj])[different]==np.sign(actual[ii]-actual[jj])[different])) if different.any() else None,decision_score_sign_accuracy=float(np.mean(np.sign(decision_scores[ii]-decision_scores[jj])[different]==np.sign(actual[ii]-actual[jj])[different])) if different.any() else None,mean_score_spearman=float(spearmanr(mean_scores,actual).statistic),elite_mean_top3_regret=float((actual[order[:3]].mean()-np.sort(actual)[:3].mean())/span),best_top3_regret=float((actual[order[:3]].min()-actual.min())/span),point_selected_coverage=bool(pe[i]<=pr[i]+1e-9),pair_selected_row_coverage=bool(np.all(re[i]<=rr[i]+1e-9)),regret_bound=float(s['regret_bound'][i]),latent_regret_bound_covers=bool(actual[i]-actual.min()<=s['regret_bound'][i]+1e-9))
    predictions={'NGC-best':predicted,'pointwise':s['point'],'pointwise-upper':s['point'],'relative-regret':s['relative']}
    rankings={'NGC-best':predicted,'pointwise':s['point'],'pointwise-upper':s['upper'],'relative-regret':s['regret_bound']}
    methods={m:one(m,chosen[m],rankings[m],predictions[m]) for m in METHODS}
    oracle={}
    for name,index in [('realized-ngc',np.argmin(actual)),('native-terminal-margin',np.argmin(terminal)),('native-minimum-margin',np.argmin(minimum))]:
        oracle[name]=dict(index=int(index),terminal_margin=float(terminal[index]),minimum_margin=float(minimum[index]),position_error=float(pos[index,-1]),angular_error=float(angle[index,-1]),any_native_hit=bool((M[index]<1).any()),latent_regret=float(actual[index]-actual.min()),realized_ngc=float(actual[index]),physical_proxy=float(physical[index]))
    report=dict(coverage=coverage,methods=methods,oracle=oracle,any_native_candidate=bool((M<1).any()),candidate_native_hits=int((M<1).any(1).sum()),minimum_terminal_margin=float(terminal.min()),minimum_trajectory_margin=float(minimum.min()),predicted_to_actual_rmse=float(np.sqrt(np.mean((predicted-actual)**2))),pointwise_to_actual_rmse=float(np.sqrt(np.mean((s['point']-actual)**2))),raw_pair_difference_rmse=float(np.sqrt(np.mean(((actual[:,None]-actual[None,:])-(predicted[:,None]-predicted[None,:]))[mask]**2))),relative_pair_difference_rmse=float(np.sqrt(np.mean(re[mask]**2))),mean_pair_radius=float(rr[mask].mean()),mean_point_radius=float(pr.mean()))
    arrays=dict(**s,features=features,realized_ngc=actual,native_margin=M,native_position=pos,native_angle=angle,physical_proxy=physical)
    return report,arrays
