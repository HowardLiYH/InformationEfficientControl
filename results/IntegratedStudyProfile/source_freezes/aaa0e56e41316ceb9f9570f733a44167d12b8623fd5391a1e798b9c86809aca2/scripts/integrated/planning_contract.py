"""Pure prospective budget arithmetic; NOT used by the frozen profile workers.

The full-controller implementation of horizon clipping still needs verification
before evaluation. This module prevents silently counting beyond the task end.
"""
def schedule(horizon=25, prefix=25, budget='per_query', total_actions=200):
    assert horizon in (25,50,75) and prefix in (5,25)
    assert budget in ('per_query','transition_cap','episode_cap')
    assert total_actions==200
    if budget=='transition_cap':assert prefix==25
    if budget=='episode_cap':assert prefix==5 and horizon==25
    rows=[]
    for q,t in enumerate(range(0,total_actions,prefix)):
        h=min(horizon,total_actions-t)
        n=9001 if budget=='per_query' else (45005//(h//5) if budget=='transition_cap' else (1801 if q<8 else 1800))
        population=[(n-1)//30+(i<(n-1)%30) for i in range(30)]
        rows.append(dict(query=q,at_action=t,horizon=h,execution_prefix=min(prefix,total_actions-t),sequence_scores=n,future_latent_transitions=n*(h//5),samples=sum(population),final_mean_scores=1,populations=population))
    return rows
