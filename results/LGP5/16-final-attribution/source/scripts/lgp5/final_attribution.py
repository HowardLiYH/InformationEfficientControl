"""Final descriptive attribution from saved outcomes only; no fitting or new queries."""
import json
import os
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'results/LGP5'
OUT = Path(os.environ['IEC_LGP5_RUN_DIR'])
summary = json.loads((BASE/'13-matched-analysis/summary.json').read_text())
cells = json.loads((BASE/'13-matched-analysis/cells.json').read_text())
transitions = json.loads((BASE/'13-matched-analysis/depth_transitions.json').read_text())
readout = json.loads((BASE/'14-saved-outcome-readout/readout.json').read_text())
groups = {}
for group in ('development', 'calibration', 'evaluation'):
    cc = [c for c in cells if c['group'] == group]
    tt = [t for t in transitions if t['group'] == group]
    rr = [r for r in readout['rows'] if r['group'] == group]
    pairs = sorted({c['pair'] for c in cc})
    sign_flips = []
    ug_flips = []
    for pair in pairs:
        a, b = [c for c in cc if c['pair'] == pair]
        if a['target'] * b['target'] < 0:
            sign_flips.append(pair)
        if (a['margins']['U']-a['margins']['G']) * (b['margins']['U']-b['margins']['G']) < 0:
            ug_flips.append(pair)
    groups[group] = dict(
        episodes=len(pairs), seed_cells=len(cc),
        marginal_preference_seed_flip_pairs=sign_flips,
        full_budget_U_G_preference_seed_flip_pairs=ug_flips,
        mean_target=mean(c['target'] for c in cc),
        mean_protection_gap=mean(c['protection_gap'] for c in cc),
        physical_deteriorations_with_predicted_improvement=sum(t['predicted_gain']>1e-7 and t['physical_gain'] < -1e-7 for t in tt),
        depth_transitions=len(tt),
        mean_gain_from_probe={k:mean(c['marginal_value'][k] for c in cc) for k in ('AU','AG','UG')},
        adaptive_choices={k:sum(c['choices']['A']==k for c in cc) for k in ('AU','AG','UG')},
        realized_readout=dict(
            rows=len(rr),
            improved=sum(r['realized_ngc_oracle_margin']<r['selected_margin']-1e-7 for r in rr),
            worsened=sum(r['realized_ngc_oracle_margin']>r['selected_margin']+1e-7 for r in rr),
            unchanged=sum(abs(r['realized_ngc_oracle_margin']-r['selected_margin'])<=1e-7 for r in rr),
            predicted_selected_hits=sum(r['selected_hit'] for r in rr),
            realized_ngc_selected_hits=sum(r['realized_ngc_oracle_hit'] for r in rr),
            available_hit_pools=sum(r['available_hit'] for r in rr),
            mean_predicted_selected_margin=mean(r['selected_margin'] for r in rr),
            mean_realized_ngc_selected_margin=mean(r['realized_ngc_oracle_margin'] for r in rr),
            mean_physical_best_margin=mean(r['physical_oracle_margin'] for r in rr)))

resources = dict(summary['resources'])
# Run06 completed pair35's prior and search; recovery invokes that prior again.
# The preserved run13 field counted logical contexts, not actual prior executions.
resources['logical_context_prior_inferences'] = resources.pop('context_prior_inferences')
resources['actual_context_prior_inferences'] = resources['logical_context_prior_inferences'] + 1
resources['total_actual_prior_inferences'] = resources['actual_context_prior_inferences'] + resources['closed_loop_prior_inferences']
resources['total_scored_model_sequences'] = sum(resources[k] for k in ('context_sequence_scores','recovery_diagnostic_sequence_scores','closed_loop_sequences'))
resources['additional_saved_outcome_ngc_scores'] = readout['additional_evaluator_ngc_scores']
resources['accounting_correction'] = 'Run13 context_prior_inferences=12 counts logical contexts; actual context executions=13, including pair35 recovery. Earlier artifact is preserved. All CPU was already charged.'
report = dict(groups=groups, resources=resources, new_fits=0, new_model_sequences=0, new_simulator_actions=0, inference='Descriptive, clustered source episodes; no independence or population-significance claim.')
(OUT/'attribution.json').write_text(json.dumps(report, indent=2)+'\n')

lines = ['# LGP5 complete matched outcomes', '', 'Native terminal margin is smaller-is-better. Native success uses the original strict M<1 rule. The initial-query rows are fixed 25-action counterfactual replays, not full-episode controller outcomes. Two seed cells share each source episode.', '', '## Prospective initial queries', '', '| Pair / seed cell | U | G | UU | UG | Adaptive | Protected allocation oracle |', '|---|---:|---:|---:|---:|---:|---:|']
for c in cells:
    if c['group']=='evaluation':
        lines.append('| '+str(c['pair'])+' / '+str(c['cell'])+' | '+' | '.join(f'{c["margins"][k]:.6f}' for k in ('U','G','UU','UG','A','allocation_oracle'))+' |')
lines += ['', '## Four-episode descriptive aggregates', '', '| Method | Mean terminal margin | Query hits / 8 dependent cells | Mean inspected selection regret |', '|---|---:|---:|---:|']
for k, m in summary['groups']['evaluation']['methods'].items():
    lines.append(f'| {k} | {m["mean_terminal_margin"]:.6f} | {m["native_hits"]}/8 | {m["mean_selection_regret"]:.6f} |')
lines += ['', 'The oracle rows use evaluator-only physical outcomes; they are not deployable controllers. The protected oracle ranges over AU/AG/UG; the all-bank oracle also includes U/G/UU. Candidate coverage is restricted to 16 inspected plans per output, not every searched plan.', '', '## Actual closed-loop cell: pair98, seed cell0', '', '| Controller | Native success | First hit | Terminal / minimum M | Position error | Angular error (rad) | Pusher path | CPU seconds |', '|---|---|---:|---:|---:|---:|---:|---:|']
for e in summary['closed_loop']:
    lines.append(f'| {e["method"]} | {e["success"]} | {e["first_hit_time"]} | {e["terminal_margin"]:.6f} / {e["minimum_margin"]:.6f} | {e["position_error"]:.6f} | {e["angle_error"]:.6f} | {e["pusher_path_length"]:.6f} | {e["cpu_seconds"]:.6f} |')
lines += ['', 'All five episodes finish at the first 25-action block. This is actual controller execution, but supplies no later replanning/history comparison and cannot estimate a population success advantage. Each controller scores exactly9001 deployment sequences; prior and allocation overhead are reported separately.', '', '## Evidence', '', 'Exact cells, depth curves and transitions: results/LGP5/13-matched-analysis. Realized-score diagnostics: run14. This generated table and final corrected accounting: run16. All development/calibration rows remain in the machine-readable evidence; no row was excluded after observing outcomes.', '']
(OUT/'RESULTS.md').write_text('\n'.join(lines))
print(json.dumps(report, indent=2))
