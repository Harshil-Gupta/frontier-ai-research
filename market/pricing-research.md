# Cost and founder access · 26 December 2026

**No budget was activated.** The [Modal public price list](https://modal.com/pricing) showed per-second L4 $0.000206, T4 $0.000150, A100 80 GB $0.000747, physical CPU core $0.0000131 and GiB RAM $0.00000222. These are posted rates, not measured credits, available capacity or throughput. At 3,600 seconds an L4 alone is $0.7416 per hour. One L4 plus one core and 8 GiB is $0.852696 per hour. A T4 with the same extras is $0.651096. The A100 GPU alone is $2.6892.

For planning only use ₹100/USD as a round conversion assumption, not a current FX quote, plus 15% contingency and round the L4 combination up to **₹100/hour**. Storage, tax, larger CPU requests, idle allocation, restarts and networking may exceed that reserve. The figures below cap optional hours and reserve cash. Verify the full bill and request approval before any future expense. No free credits assumed.

| Monthly scenario | Illustrative cap | Feasible work | What remains out of reach |
|---|---|---|---|
| ₹0 | Local only | Synthetic controls, event replay, SQLite, small tabular policies, public specification review. Optional local inference only with existing weights and resources. | Independent deployment data, reliable voice labeling and large-model comparisons |
| ₹5,000 | 30 L4 hours plus ₹2,000 reserved | Profile one small model, two prompt baselines and selected checker cases after CPU gates | Credible broad training comparison |
| ₹20,000 | 120 L4 hours plus ₹8,000 reserved | Several local-model configurations or a small adapter experiment if fit and throughput are first measured | Broad online policy optimization and high-quality external labels |
| ₹50,000 | 300 L4 hours plus ₹20,000 reserved | Replicate promising ablations or prioritize specialist review over more rollouts | Frontier training or a representative customer cohort |

Model size alone does not determine fit. A 1.5B-parameter model at two bytes per parameter needs about 3 GB just for weights. Activations, cache, optimizers and runtime add overhead. Verify existing RAM and weights separately. Cap a future pilot by elapsed allocation, measure tokens per second and actual memory, then project from observed tokens plus failed generations. Stop rather than crossing a cap. Three time-boxed study caps total nine optional L4 hours, about ₹900 under these assumptions. They are limits, not a forecast that all planned runs will finish.

## What is accessible to one founder?

| Direction | Hardware and data | Access, distribution and concentration |
|---|---|---|
| H9 | CPU plus two independent implementations establishes software transfer only. Consumer hardware suffices for the initial diagnostic. Genuine customer decision pairs remain missing. | Publishable in principle as a local comparator after authorization. Reach teams with public simulators. Moderate to high concentration until applied customers participate. |
| H2 | Runnable local grader fixtures now. Public tests reveal mechanisms but can contaminate evaluation. Need expert labels for ambiguous tasks. | Open test cases can attract task authors, who may prefer to fix their own graders. Labor budgets may be project-specific and concentrated among model suppliers. |
| H3 | Local scripted agents suffice for mechanics. Hidden state and stochastic continuations can dominate costs. | Open checkpoint adapters can reach developers outside labs. Hosting real traces risks long procurement. Short paid reviews could run entirely on customer machines. |
| N1 and N11 | A standard laptop and synthetic events suffice for quick disproof. | Broad developer access and modest capital. Native retries, ordinary tests and platform features reduce independent pricing power. |

Assume two evenings and one weekend block each week, approximately eight hours. This is a planning choice, not a reported schedule. Keep one active experiment. Aim to discover whether time is spent on intellectually engaging experimental design or maintaining bespoke adapters. Lack of enthusiasm for the latter is a real stop signal.
