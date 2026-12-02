# Numbers for the manuscript
Generated 2026-12-02 00:02 WAT | seed 20261201
Primary model: binomial-normal, mu ~ N(0, 2^2), Turner prior on tau

## Haematoma recurrence
11 trials, 2342 participants; OR 0.37 (95% CrI 0.22-0.55); P(OR<0.75)=99.9%; BF10=379.0
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.42 (0.32-0.54)
Frequentist, REML + Hartung-Knapp random effects: OR 0.40 (0.26-0.60); I2=28%; PI 0.16-0.97
Leave-one-out range: OR 0.33 to 0.44 (most influential: EMMA-CAN (Shankar et al. 2026))
Restricted to low risk of bias (k=7): OR 0.38 (0.21-0.61); key P=99.6%

## Reoperation or rescue surgery
10 trials, 2349 participants; OR 0.36 (95% CrI 0.24-0.53); P(OR<0.75)=100.0%; BF10=916.1
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.37 (0.26-0.51)
Frequentist, REML + Hartung-Knapp random effects: OR 0.38 (0.28-0.50); I2=0%; PI 0.26-0.55
Leave-one-out range: OR 0.34 to 0.40 (most influential: STEM (Fiorella et al. 2024))
Restricted to low risk of bias (k=7): OR 0.37 (0.24-0.58); key P=99.8%

## Functional independence (mRS 0-2)
5 trials, 1571 participants; OR 1.00 (95% CrI 0.69-1.43); P(OR>1)=49.1%; BF10=0.1
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 1.00 (0.75-1.33)
Frequentist, REML + Hartung-Knapp random effects: OR 1.00 (0.75-1.34); I2=0%; PI 0.67-1.50
Leave-one-out range: OR 0.93 to 1.07 (most influential: EMMA-CAN (Shankar et al. 2026))
Restricted to low risk of bias (k=3): OR 0.92 (0.57-1.48); key P=34.7%

## All-cause mortality
10 trials, 2521 participants; OR 0.71 (95% CrI 0.44-1.10); P(OR<0.75)=60.3%; BF10=0.4
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.73 (0.49-1.08)
Frequentist, REML + Hartung-Knapp random effects: OR 0.73 (0.35-1.50); I2=42%; PI 0.17-3.08
Leave-one-out range: OR 0.60 to 0.82 (most influential: MEMBRANE (Kellner et al. 2026))
Restricted to low risk of bias (k=7): OR 0.97 (0.58-1.58); key P=15.6%

## Serious adverse events
6 trials, 2331 participants; OR 0.90 (95% CrI 0.67-1.23); P(OR<1.25)=97.9%; BF10=0.1
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.89 (0.73-1.10)
Frequentist, REML + Hartung-Knapp random effects: OR 0.90 (0.67-1.19); I2=12%; PI 0.68-1.17
Leave-one-out range: OR 0.86 to 0.99 (most influential: MAGIC-MT (Liu et al. 2024))
Restricted to low risk of bias (k=5): OR 0.91 (0.64-1.37); key P=95.0%

## Procedure-related complications
Not pooled. See Supplement Table 7 for component events by trial and arm.

## Sampler
4 chains, 6000 iterations, 2000 warm-up, 16000 post-warm-up draws per model.
Across all fitted models: max R-hat 1.0018, min bulk ESS 3117, min tail ESS 3963, 2 divergent transitions.
BF10 by bridge sampling against a null model (mu = 0) with the same trial baselines and tau prior; Savage-Dickey (logspline density at 0) is a cross-check, valid only where the null lies within the posterior.
