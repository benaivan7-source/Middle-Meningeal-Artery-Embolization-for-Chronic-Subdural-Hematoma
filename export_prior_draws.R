###############################################################################
## Export posterior draws for the non-primary priors
##
## MMAE_Full_Analysis.Rmd saves only the primary fit, so panel C of the main
## figures can show only one of the three curves its legend describes. This
## script refits the sceptical and alternative-heterogeneity models and saves
## the pooled log-odds-ratio draws.
##
## Settings match the analysis, so each refit reproduces the estimate already
## in master_results.csv; the script checks that and flags any disagreement.
##
## Safe to re-run. Completed outcome/prior pairs are skipped, and a failure in
## one fit no longer stops the rest.
##
## Usage:  source("export_prior_draws.R")
###############################################################################

OUT_ROOT <- "outputs"

## Must match MMAE_Full_Analysis.Rmd.
SEED <- 20261201
MCMC <- list(chains = 4, iter = 6000, warmup = 2000, thin = 1,
             adapt_delta = 0.995, max_treedepth = 15)
METAREG_BETA_SD <- 0.82

## Parallel workers. Four parallel chains carrying full draw matrices can
## exhaust memory and kill a worker, which surfaces as
##   Error in serialize(data, node$con, xdr = FALSE)
## Drop to 1 if that happens again; chains then run sequentially.
CORES <- 2

## Keep the compiled Stan program between fits. Costs memory, saves a
## recompile. Set FALSE if memory is tight.
REUSE_COMPILED <- TRUE

PRIOR_SET <- list(
  sceptical  = list(mu_mean = 0, mu_sd = 0.5, tau = "turner"),
  halfcauchy = list(mu_mean = 0, mu_sd = 2.0, tau = "halfcauchy")
)

OUTCOMES <- list(
  recur     = list(label = "Haematoma recurrence",              turner = c(-1.050, 0.855)),
  mrs_0_2   = list(label = "Functional independence (mRS 0-2)", turner = c(-1.385, 0.865)),
  mortality = list(label = "All-cause mortality",               turner = c(-2.085, 0.775)),
  reop      = list(label = "Reoperation or rescue surgery",     turner = c(-1.050, 0.855)),
  sae       = list(label = "Serious adverse events",            turner = c(-1.050, 0.855))
)

suppressPackageStartupMessages({
  library(dplyr); library(readr); library(brms); library(posterior)
})

DIR_DATA <- file.path(OUT_ROOT, "01_data")
DIR_FITS <- file.path(OUT_ROOT, "12_model_objects")
MANIFEST <- readr::read_csv(file.path(OUT_ROOT, "10_manifest", "master_results.csv"),
                            show_col_types = FALSE)

options(mc.cores = CORES)
set.seed(SEED)

TAU_PRIOR_CODE <- c(turner     = "lognormal(tau_p1, tau_p2)",
                    halfcauchy = "cauchy(0, tau_p1)")

tau_hyper <- function(family, turner) switch(family,
  turner     = c(turner[1], turner[2]),
  halfcauchy = c(0.5, 1),
  stop("unknown tau prior: ", family))

bnhm_stanvars <- function(spec, turner) {
  th <- tau_hyper(spec$tau, turner)
  brms::stanvar(as.numeric(spec$mu_mean),      name = "mu_m") +
    brms::stanvar(as.numeric(spec$mu_sd),      name = "mu_s") +
    brms::stanvar(as.numeric(th[1]),           name = "tau_p1") +
    brms::stanvar(as.numeric(th[2]),           name = "tau_p2") +
    brms::stanvar(as.numeric(METAREG_BETA_SD), name = "beta_s")
}

bnhm_priors <- function(tau_family)
  c(brms::set_prior("normal(0, 10)", nlpar = "a"),
    brms::set_prior(TAU_PRIOR_CODE[[tau_family]], class = "sd", nlpar = "t"),
    brms::set_prior("normal(mu_m, mu_s)", nlpar = "t"))

BNHM_FORMULA <- brms::bf(events | trials(n) ~ a + t * treat,
                         a ~ 0 + study, t ~ 1 + (1 | study), nl = TRUE)

to_long <- function(d) {
  dplyr::bind_rows(
    dplyr::transmute(d, study, author, events = event.e, n = n.e, treat = 1),
    dplyr::transmute(d, study, author, events = event.c, n = n.c, treat = 0)
  ) |> dplyr::mutate(study = droplevels(factor(study)))
}

mf <- function(label, model_name, quantity_name, field = "value") {
  r <- MANIFEST[MANIFEST$outcome == label & MANIFEST$model == model_name &
                MANIFEST$quantity == quantity_name, ]
  if (nrow(r) == 0) NA_real_ else suppressWarnings(as.numeric(r[[field]][1]))
}

TEMPLATE <- new.env(parent = emptyenv())
STATUS   <- list()

for (oid in names(OUTCOMES)) {
  o <- OUTCOMES[[oid]]
  f_primary <- file.path(DIR_FITS, paste0(oid, "_BNHM_primary.rds"))
  if (!file.exists(f_primary)) { message("skip ", oid, ": no saved primary fit"); next }

  d <- readr::read_csv(file.path(DIR_DATA, paste0(oid, "_as_analysed.csv")),
                       show_col_types = FALSE) |>
    dplyr::filter(!is.na(event.e), !is.na(event.c), !is.na(n.e), !is.na(n.c))
  long <- to_long(d)

  for (nm in names(PRIOR_SET)) {
    out_csv <- file.path(DIR_FITS, sprintf("%s_mu_draws_%s.csv", oid, nm))
    if (file.exists(out_csv)) {
      message("have  ", oid, " / ", nm)
      STATUS[[length(STATUS) + 1]] <- data.frame(outcome = oid, prior = nm,
                                                 status = "already present")
      next
    }

    spec <- PRIOR_SET[[nm]]
    message("fitting ", oid, " / ", nm)

    res <- tryCatch({
      tmpl <- if (REUSE_COMPILED) TEMPLATE[[spec$tau]] else NULL
      if (is.null(tmpl) && spec$tau == "turner") tmpl <- readRDS(f_primary)

      ## save_pars(all = TRUE) is deliberately NOT set: it is only needed for
      ## bridge sampling, and retaining every parameter is what pushes a
      ## parallel worker over its memory limit.
      args <- list(prior = bnhm_priors(spec$tau),
                   stanvars = bnhm_stanvars(spec, o$turner),
                   chains = MCMC$chains, iter = MCMC$iter,
                   warmup = MCMC$warmup, thin = MCMC$thin,
                   control = list(adapt_delta = MCMC$adapt_delta,
                                  max_treedepth = MCMC$max_treedepth),
                   cores = CORES, seed = SEED, refresh = 0)

      fit <- if (is.null(tmpl)) {
        do.call(brms::brm, c(list(formula = BNHM_FORMULA, data = long,
                                  family = binomial("logit")), args))
      } else {
        ## No recompile = FALSE: brms must be free to rebuild when the tau
        ## prior changes the Stan program, or it silently keeps the old prior.
        do.call(stats::update, c(list(object = tmpl, newdata = long), args))
      }

      if (REUSE_COMPILED && is.null(TEMPLATE[[spec$tau]]))
        assign(spec$tau, fit, envir = TEMPLATE)

      mu <- as.numeric(posterior::as_draws_matrix(fit, variable = "b_t_Intercept"))
      if (length(mu) == 0) stop("sampler returned no draws")

      readr::write_csv(data.frame(mu = mu), out_csv)

      got <- stats::median(exp(mu))
      ref <- mf(o$label, paste0("BNHM_", nm), "pooled_OR")
      if (is.finite(ref)) {
        rel <- abs(got - ref) / ref
        message(sprintf("  OR %.4f (manifest %.4f, %.2f%% difference)%s",
                        got, ref, 100 * rel,
                        if (rel > 0.02) "   <-- CHECK: differs from the reported value" else ""))
        note <- sprintf("%.2f%% vs manifest", 100 * rel)
      } else {
        message(sprintf("  OR %.4f (no manifest entry to compare)", got))
        note <- "no manifest entry"
      }

      ## Release the fit before the next one starts.
      if (!identical(fit, TEMPLATE[[spec$tau]])) rm(fit)
      invisible(gc(verbose = FALSE))
      note
    },
    error = function(e) {
      message("  FAILED: ", conditionMessage(e))
      invisible(gc(verbose = FALSE))
      paste("failed:", conditionMessage(e))
    })

    STATUS[[length(STATUS) + 1]] <- data.frame(
      outcome = oid, prior = nm,
      status = if (file.exists(out_csv)) "written" else "missing",
      note = res)
  }
}

cat("\n")
print(dplyr::bind_rows(STATUS))

missing <- dplyr::bind_rows(STATUS)
missing <- missing[missing$status == "missing", ]
if (nrow(missing)) {
  message("\n", nrow(missing), " fit(s) did not complete. Re-run this script: ",
          "finished outcomes are skipped, so it resumes where it stopped. ",
          "If the same failure recurs, set CORES <- 1 at the top.")
} else {
  message("\nAll draws exported. Re-knit MMAE_Figures.Rmd to pick them up.")
}
