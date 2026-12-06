"""Produce editable Beamer slides and a keyed speaker script for both talk lengths."""
import json
from pathlib import Path
slides=json.loads(Path("talks.json").read_text())
short=[0,1,3,4,6,7,9,11,14]
long=list(range(14))+[15,14]
details=[
"Ask the listener to imagine two visually similar block placements. Draw the pusher on opposite sides. Even with equal position and angle errors, the next contact can change dramatically. This drawing is intuition, not a claim about a specific experimental frame.",
"Sketch the frozen encoder, predictor, search and action return. Draw a vertical line between the deployed controller and our evaluator. On the evaluator side put exact physical restoration, realized future encodings and the goal margin. On the deployment side put past images, actions, graph and proposed sequence. If asked about cost, distinguish the 9,001 sequence evaluations from native physics execution.",
"Point to the difference between time of first hit and the last frame. Give an example with an early hit followed by motion away from the target. Then use two suffix policies to illustrate why the same endpoint can receive different continuation values. Add that H50 predictions and a trajectory replanned after 25 actions have different futures.",
"Derive the identity on a board: success during prefix or survival of prefix followed by later success. These are disjoint. Taking the expectation gives the hitting probability. For intuition, if an already fixed prefix hits deterministically, the value is one for every suffix seed. Otherwise the continuation controller must still solve the task.",
"Draw U/G/E/J as four columns above a 16-row seed matrix. Cross out a physically identical column. Circle the largest estimation count, applying U first on ties. Draw a second matrix with just the chosen prefix and U, using completely different seed indices. The selected prefix can alter the entire subsequent physical trajectory.",
"Use two equally good fair coins with one observation each. The maximum observed success is one unless both are zero, giving expectation 0.75 for a true value of 0.5. With identical coins driven by perfectly shared draws the bias can disappear. This illustrates why our inequality is weak and why we do not simply subtract a universal optimism penalty.",
"Have the listener calculate 10+7-1+5. Then divide by 20 times 16. If we divided by four changed sources we would answer a different post-selection question. Compare the 16 unchanged decisions with a hypothetical unknown action that happened to fail 16 times; the former has a known zero contrast, the latter an uncertain absolute probability.",
"Orient the listener to the zero line and all 20 source IDs. Discuss the case choosing E with 11 versus one fresh success. Then discuss J with zero versus one, and why one negative observation does not establish the true harm on that source. The figures are paired physical completions, not latent-loss units.",
"For a zero count with 16 streams, evaluate the two-sided marginal upper endpoint at about 0.206. Explain why many simultaneous comparisons widen it. Contrast that with the exactly zero change for identical prefixes. The fact that 22 discordant paired runs favor the chosen action does not license treating 320 observations as 320 independent sources.",
"Walk from 41 G-only and 12 U-only successes to the difference 29/240. Explain that a source gets equal weight with both its seeds retained. Published and extended strata are kept during the bootstrap. The majority of reserved sources belong to the original prior-fitting range. More useful candidate proposals and better success under G are compatible with terminal misranking in some U contexts.",
"Compare a 0.631 median within-source ranking correlation for two endpoint scores with roughly balanced empirical ordering on the much smaller set against continuation. They do not estimate the same thing. The first uses full sampled pools, the latter only unique value-tested prefixes. Tied estimated values and restricted pools can make a strong underlying relationship hard to detect.",
"Work through FE at source 13091. Every tested prefix had zero U estimation successes there, yet FE provides a matched witness. This establishes feasibility with a stronger controller. It does not show an observable deployed signal, a gain from uncertainty modelling, or the optimal value. Small numbers and the exact objectives belong beside every result.",
"Compare 9/16 full short-feedback outcomes with 5/16 capped outcomes. These arms change the distribution of later queries. Discuss why a higher solve count and more expensive queries may both be true. Then compare H50 and H75, and the budgeted H75 result; informal comparisons across arms do not establish a general horizon optimum.",
"Contrast geometric and value-based edges on a directed contact task. In SoRB a learned policy grounds the distance estimate. A waypoint obtained from our geometric graph is cheaper to specify but its distance has no verified interpretation as a hit probability. Explain why a classical MPC theorem would require a terminal invariant set and decrease condition.",
"Conclude with the three levels of evidence: a paired observed physical result, an estimate of the expected effect under fresh seeds, and a claim about an unseen task distribution. Only the first is observed without a statistical model. Emphasize that the central scientific choice was to keep these three levels separate.",
"Invite an interviewer to challenge the unit of replication, the exposure ledger, or the consequence of removing privileged repetitions. Answer each using the design, and name the specific evidence that would change your interpretation. Keep future methodological ideas explicitly separate from completed evidence."]
pre=r"""\documentclass[aspectratio=169,10pt]{beamer}
\usepackage{booktabs,graphicx,amsmath,tikz}
\definecolor{ink}{HTML}{17364A}\definecolor{accent}{HTML}{116D71}
\usecolortheme[named=ink]{structure}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}{\hfill\insertframenumber\hspace{1em}\vspace{.6em}}
\setbeamercolor{frametitle}{fg=ink}
\setbeamercolor{subtitle}{fg=accent}
\setbeamersize{text margin left=1cm,text margin right=1cm}
\begin{document}
"""
for name,indices,minutes in (("interview",short,[.75,1.3,1.4,1.6,1.4,1.6,1.3,1.2,1.1]),("technical",long,[1,1.6,1.6,2.1,2.2,1.7,1.8,2,2,1.9,1.8,2.1,2,1.7,1.5,1.3])):
    out=[pre];notes=["# Speaker notes for the "+name+" talk",f"Planned duration {sum(minutes):.1f} minutes. Times include walking through figures and calculations."]
    for position,(idx,duration) in enumerate(zip(indices,minutes),1):
        title,lead,body,cue=slides[idx]
        short_details=details[idx] if name=="technical" else details[idx].split(". ")[0]+"."
        if position==1:
            frame=r"\begin{frame}[plain]\vfill{\color{ink}\LARGE\bfseries "+lead+r"\par}\vspace{1em}"+body+r"\vfill"
        else:
            frame=r"\begin{frame}{"+title+r"}\large {\color{accent}\bfseries "+lead+r"\par}\vspace{.9em}"+body
        out.append(frame+"\n"+r"\note{"+cue.replace("%",r"\%")+" "+short_details.replace("%",r"\%")+r"}\end{frame}")
        notes.extend([f"\n## {position}. {title} ({duration:.1f} min)",cue,short_details])
    Path(name+".tex").write_text("\n".join(out)+"\n\\end{document}\n")
    Path(name+"_notes.md").write_text("\n\n".join(notes)+"\n")
