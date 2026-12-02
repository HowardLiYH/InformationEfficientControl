"""Evaluator-only physical-margin decisions and simultaneous-error diagnostics."""
import numpy as np
from scipy.stats import spearmanr
from diagnostics import native
from native_calibration import METHODS,select

def pool(artifact,features,predicted,best,realized_ngc,pred_latents,actual_latents,traces,flags,goal,physical):
    chosen,s=select(artifact,features,predicted,best)
    pos,angle,M=native(traces,goal);assert np.array_equal(M[:,1:]<1,flags)
    truth=M[:,-1];minimum=M.min(1);mask=~np.eye(len(truth),dtype=bool)
    pe=abs(truth-s['point']);err=abs((truth[:,None]-truth[None,:])-(s['relative'][:,None]-s['relative'][None,:]))
    pr=float(artifact['point_q'])*s['point_scale'];rr=float(artifact['relative_q'])*s['pair_scale']
    coverage=dict(point_context=bool(np.all(pe<=pr+1e-9)),relative_context=bool(np.all(err[mask]<=rr[mask]+1e-9)),point_candidate_fraction=float(np.mean(pe<=pr+1e-9)),pair_fraction=float(np.mean(err[mask]<=rr[mask]+1e-9)),max_point_score=float((pe/s['point_scale']).max()),max_pair_score=float((err[mask]/s['pair_scale'][mask]).max()))
    ii,jj=np.triu_indices(len(truth),1);different=truth[ii]!=truth[jj];span=max(float(np.ptp(truth)),1e-8)
    means={'NGC-best':predicted,'pointwise-native':s['point'],'relative-native':s['relative'],'relative-regret-native':s['relative']}
    decisions={**means,'relative-regret-native':s['regret_bound']}
    methods={}
    for name in METHODS:
        i=chosen[name];mean=means[name];decision=decisions[name];order=np.argsort(decision,kind='stable');hits=np.flatnonzero(M[i]<1)
        corr=float(spearmanr(mean,truth).statistic) if np.ptp(mean)>0 and np.ptp(truth)>0 else None
        methods[name]=dict(index=int(i),terminal_margin=float(truth[i]),minimum_margin=float(minimum[i]),position_error=float(pos[i,-1]),angular_error=float(angle[i,-1]),any_native_hit=bool(len(hits)),first_hit=int(hits[0]) if len(hits) else None,physical_candidate_regret=float(truth[i]-truth.min()),realized_ngc=float(realized_ngc[i]),latent_regret=float(realized_ngc[i]-realized_ngc.min()),predicted_ngc=float(predicted[i]),prediction_error=float(np.linalg.norm(pred_latents[i]-actual_latents[i])),mean_score_sign_accuracy=float(np.mean(np.sign(mean[ii]-mean[jj])[different]==np.sign(truth[ii]-truth[jj])[different])) if different.any() else None,decision_score_sign_accuracy=float(np.mean(np.sign(decision[ii]-decision[jj])[different]==np.sign(truth[ii]-truth[jj])[different])) if different.any() else None,spearman=corr,elite_mean_top3_regret=float((truth[order[:3]].mean()-np.sort(truth)[:3].mean())/span),best_top3_regret=float((truth[order[:3]].min()-truth.min())/span),point_selected_covered=bool(pe[i]<=pr[i]+1e-9),relative_selected_row_covered=bool(np.all(err[i]<=rr[i]+1e-9)),regret_bound=float(s['regret_bound'][i]),bound_covers=bool(truth[i]-truth.min()<=s['regret_bound'][i]+1e-9),bound_less_than_observed_span=bool(s['regret_bound'][i]<np.ptp(truth)))
    oracle={}
    for name,i in [('realized-ngc',np.argmin(realized_ngc)),('native-terminal-margin',np.argmin(truth)),('native-minimum-margin',np.argmin(minimum))]:
        oracle[name]=dict(index=int(i),terminal_margin=float(truth[i]),minimum_margin=float(minimum[i]),any_native_hit=bool((M[i]<1).any()),physical_candidate_regret=float(truth[i]-truth.min()))
    report=dict(coverage=coverage,methods=methods,oracle=oracle,any_native_candidate=bool((M<1).any()),candidate_native_hits=int((M<1).any(1).sum()),native_cost_span=float(np.ptp(truth)),point_native_rmse=float(np.sqrt(np.mean(pe**2))),relative_pair_rmse=float(np.sqrt(np.mean(err[mask]**2))),mean_point_radius=float(pr.mean()),mean_pair_radius=float(rr[mask].mean()))
    return report,dict(**s,features=features,realized_ngc=realized_ngc,native_margin=M,native_position=pos,native_angle=angle,physical_proxy=physical)
