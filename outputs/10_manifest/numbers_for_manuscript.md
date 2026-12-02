# Numbers for the manuscript
Generated 2026-12-02 16:42 WAT | seed 20261201
Primary model: binomial-normal, mu ~ N(0, 2^2), Turner prior on tau

## Haematoma recurrence
13 trials, 2620 participants; OR 0.41 (95% CrI 0.28-0.57); P(OR<0.75)=99.9%; BF10=946.2
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.44 (0.35-0.55)
Frequentist, REML + Hartung-Knapp random effects: OR 0.44 (0.32-0.61); I2=19%; PI 0.25-0.79
Leave-one-out range: OR 0.38 to 0.46 (most influential: EMMA-CAN (Shankar et al. 2026))
Restricted to low risk of bias (k=7): OR 0.38 (0.21-0.61); key P=99.6%

## Reoperation or rescue surgery
12 trials, 2627 participants; OR 0.35 (95% CrI 0.24-0.49); P(OR<0.75)=100.0%; BF10=7279.6
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.36 (0.26-0.48)
Frequentist, REML + Hartung-Knapp random effects: OR 0.37 (0.29-0.47); I2=0%; PI 0.26-0.52
Leave-one-out range: OR 0.33 to 0.38 (most influential: STEM (Fiorella et al. 2024))
Restricted to low risk of bias (k=7): OR 0.37 (0.24-0.58); key P=99.8%

## Functional independence (mRS 0-2)
6 trials, 1773 participants; OR 1.03 (95% CrI 0.75-1.41); P(OR>1)=58.6%; BF10=0.1
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 1.03 (0.79-1.34)
Frequentist, REML + Hartung-Knapp random effects: OR 1.03 (0.82-1.30); I2=0%; PI 0.73-1.45
Leave-one-out range: OR 0.98 to 1.09 (most influential: EMMA-CAN (Shankar et al. 2026))
Restricted to low risk of bias (k=3): OR 0.92 (0.57-1.48); key P=34.7%

## All-cause mortality
11 trials, 2735 participants; OR 0.74 (95% CrI 0.48-1.12); P(OR<0.75)=52.0%; BF10=0.3
BF10 method: bridge sampling
Frequentist, Mantel-Haenszel common effect (no CC): OR 0.76 (0.52-1.10)
Frequentist, REML + Hartung-Knapp random effects: OR 0.77 (0.41-1.46); I2=37%; PI 0.23-2.65
Leave-one-out range: OR 0.64 to 0.85 (most influential: MEMBRANE (Kellner et al. 2026))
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
Across all fitted models: max R-hat 1.0025, min bulk ESS 3012, min tail ESS 3646, 0 divergent transitions.
BF10 by bridge sampling against a null model (mu = 0) with the same trial baselines and tau prior; Savage-Dickey (logspline density at 0) is a cross-check, valid only where the null lies within the posterior.
