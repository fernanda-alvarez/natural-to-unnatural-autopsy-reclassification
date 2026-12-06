args <- commandArgs(trailingOnly = FALSE)
file_arg <- grep("^--file=", args, value = TRUE)
root <- dirname(normalizePath(sub("^--file=", "", file_arg[1]), winslash = "/", mustWork = TRUE))
d <- file.path(root, "data"); out <- file.path(root, "analysis_output")
dir.create(out, showWarnings = FALSE, recursive = TRUE)
p <- read.csv(file.path(d, "primary_estimates.csv"), stringsAsFactors = FALSE, colClasses = c(report_no = "character"))
s <- read.csv(file.path(d, "secondary_outcomes.csv"), stringsAsFactors = FALSE, colClasses = c(report_no = "character"))
t <- read.csv(file.path(d, "initial_natural_transitions.csv"), stringsAsFactors = FALSE, colClasses = c(report_no = "character"))
m <- read.csv(file.path(d, "full_transition_matrices.csv"), stringsAsFactors = FALSE, colClasses = c(report_no = "character"))
ci <- function(x,n) base::t(vapply(seq_along(x), function(i) {
  z <- stats::binom.test(x[i],n[i],conf.level=0.95)
  c(estimate=unname(z$estimate),lower=unname(z$conf.int[1]),upper=unname(z$conf.int[2]))
},numeric(3)))
pc <- ci(as.integer(p$events),as.integer(p$denominator))
write.csv(data.frame(report_no=p$report_no,label=p$label,stratum=p$stratum,events=p$events,denominator=p$denominator,
  estimate_pct=100*pc[,1],ci95_lower_pct=100*pc[,2],ci95_upper_pct=100*pc[,3]),
  file.path(out,"primary_exact_ci.csv"),row.names=FALSE,na="")
sc <- ci(as.integer(s$events),as.integer(s$denominator))
write.csv(data.frame(report_no=s$report_no,outcome=s$outcome,events=s$events,denominator=s$denominator,
  estimate_pct=100*sc[,1],ci95_lower_pct=100*sc[,2],ci95_upper_pct=100*sc[,3]),
  file.path(out,"secondary_exact_ci.csv"),row.names=FALSE,na="")
j<-merge(p,t,by=c("report_no","stratum"),suffixes=c("_p","_t"))
ord <- match(p$report_no, j$report_no)
j <- j[ord,]
stopifnot(nrow(j)==6L,all(as.integer(j$denominator)==as.integer(j$initial_natural)),all(as.integer(j$events)==as.integer(j$total_nonnatural)))
stopifnot(all(as.integer(j$remain_natural)+as.integer(j$total_nonnatural)+as.integer(j$undetermined)==as.integer(j$initial_natural)))
un<-as.integer(j$undetermined); pe<-as.integer(j$events); den<-as.integer(j$denominator)
pc2<-ci(pe,den); cc<-ci(pe+un,den); ic<-ci(un,den)
write.csv(data.frame(report_no=j$report_no,label=j$label,stratum=j$stratum,primary_events=pe,undetermined_events=un,
  composite_events=pe+un,denominator=den,primary_pct=100*pc2[,1],primary_lower=100*pc2[,2],
  primary_upper=100*pc2[,3],composite_pct=100*cc[,1],composite_lower=100*cc[,2],
  composite_upper=100*cc[,3],increment_lower=100*ic[,2],increment_upper=100*ic[,3]),
  file.path(out,"endpoint_sensitivity_recomputed.csv"),row.names=FALSE,na="")
mc<-aggregate(count~report_no,data=m,FUN=function(x){if(any(is.na(x)))stop("Missing matrix cell");length(x)})
stopifnot(all(mc$count==25L))
writeLines(c("Validation passed.",
 "Six primary cohorts across Strata A-C close against the initial-natural transition summary.",
 "Supplied full transition matrices contain 25 nonmissing cells each.",
 paste("R:",R.version.string),
 "Intervals: exact two-sided 95% Clopper-Pearson.",
 "No pooling, between-study test, or hypothesis test was performed."),
 file.path(out,"validation.txt"),useBytes=TRUE)
