#!/usr/bin/env Rscript
# Donor-level edgeR quasi-likelihood comparison: Endometrioma vs Ovary.
# Input counts must be raw pseudobulk UMI sums from build_pseudobulk.py.
suppressPackageStartupMessages(library(edgeR))
args <- commandArgs(trailingOnly=TRUE)
if (length(args) < 3) stop("Usage: Rscript scripts/run_edger_pseudobulk.R counts.tsv metadata.csv outdir")
counts_file <- args[[1]]; meta_file <- args[[2]]; outdir <- args[[3]]
dir.create(outdir, recursive=TRUE, showWarnings=FALSE)
counts <- read.delim(counts_file, row.names=1, check.names=FALSE)
meta <- read.csv(meta_file, stringsAsFactors=FALSE)
if (!all(meta$pseudobulk_id %in% colnames(counts))) stop("Metadata pseudobulk_id does not match count columns")
meta <- meta[match(colnames(counts), meta$pseudobulk_id), , drop=FALSE]
if (anyNA(meta$pseudobulk_id)) stop("Unmatched pseudobulk metadata")
meta$major_class <- factor(meta$major_class, levels=c("Ovary", "Endometrioma"))
all_results <- list()
for (ct in sort(unique(meta$cell_type))) {
  keep <- meta$cell_type == ct & meta$major_class %in% c("Ovary", "Endometrioma")
  m <- droplevels(meta[keep, , drop=FALSE])
  donor_n <- table(m$major_class)
  if (!all(c("Ovary", "Endometrioma") %in% names(donor_n)) || any(donor_n[c("Ovary", "Endometrioma")] < 3)) next
  y <- DGEList(counts=as.matrix(counts[, m$pseudobulk_id, drop=FALSE]), samples=m)
  design <- model.matrix(~ major_class, data=m)
  keep_gene <- filterByExpr(y, design=design)
  if (sum(keep_gene) < 10) next
  y <- calcNormFactors(y[keep_gene, , keep.lib.sizes=FALSE], method="TMM")
  y <- estimateDisp(y, design, robust=TRUE)
  fit <- glmQLFit(y, design, robust=TRUE)
  test <- glmQLFTest(fit, coef="major_classEndometrioma")
  tab <- topTags(test, n=Inf, sort.by="PValue")$table
  tab$gene <- rownames(tab); tab$cell_type <- ct
  tab$n_ovary_donors <- as.integer(donor_n[["Ovary"]])
  tab$n_endometrioma_donors <- as.integer(donor_n[["Endometrioma"]])
  all_results[[ct]] <- tab
}
if (length(all_results) == 0) stop("No cell type met the minimum 3-patient-per-group rule")
res <- do.call(rbind, all_results)
res$FDR_global <- p.adjust(res$PValue, method="BH")
write.csv(res, file.path(outdir, "edger_pseudobulk_results.csv"), row.names=FALSE)
cat("Cell types tested:", length(all_results), "\n")
cat("Genes tested:", nrow(res), "\n")
cat("Results:", file.path(outdir, "edger_pseudobulk_results.csv"), "\n")
