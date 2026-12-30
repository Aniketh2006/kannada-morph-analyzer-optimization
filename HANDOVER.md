# Kannada Morphological Analyzer - Handover Guide

## 1. Purpose

This repository contains the optimized paradigm-based
Kannada morphological analyzer and the experimental
implementations used to evaluate its performance.

The work is associated with the DIDL-DL MT project
at Manipal Institute of Technology, Manipal.

Research paper:
Optimizing A Paradigm-based Kannada Morphological Analyzer

## 2. Recommended Analyzer

Use morph_kan.pl for normal morphological analysis.

This is the optimized implementation evaluated in
the end-to-end analyzer experiments.

The implementation includes:

- Optimized literal suffix matching using substr.
- An optimized dictionary loader.
- Disabled unnecessary debugging output.

Explanatory comments have been added to the major
processing sections. Obsolete commented debugging
print statements have been removed.

No executable source lines were changed during
this documentation cleanup.

## 3. Required Files

Keep the following files together in the same directory:

| File | Purpose |
| --- | --- |
| morph_kan.pl | Final optimized analyzer |
| dict_all.txt | Root dictionary and paradigm information |
| dfsa_270526.txt | Finite-state transition information |
| alloMorphMappingFile.txt | Allomorph mapping information |

The supplied allomorph mapping file is empty.
It must still be retained as a required resource.

The analyzer resolves its resource paths relative
to the current working directory.

## 4. Software Requirements

- Perl 5.36 or later.
- UTF-8 compatible input and output.
- MCE for the parallel analyzer benchmark only.

The normal serial analyzer does not require MCE.

The later research experiments used Perl 5.38.2
on Ubuntu and Perl 5.42.2 on Windows.

## 5. Running on Ubuntu

Open a terminal in the repository directory.

Check the Perl installation:

    perl -v

Check the analyzer syntax:

    perl -c morph_kan.pl

Run the supplied test input:

    perl morph_kan.pl < random_words_100.txt

Save the output:

    perl morph_kan.pl < random_words_100.txt > /tmp/kannada_analysis.txt

For a different UTF-8 input file:

    perl morph_kan.pl < input.txt > /tmp/kannada_output.txt

The analyzer processes input line by line.

## 6. Running on Windows

Install a compatible Perl distribution.

Open Command Prompt in the repository directory.

Check the Perl installation:

    perl -v

Check syntax:

    perl -c morph_kan.pl

Execute the analyzer:

    perl morph_kan.pl < random_words_100.txt

Save the output:

    perl morph_kan.pl < random_words_100.txt > kannada_analysis.txt

These redirection commands are intended for
Command Prompt (cmd.exe).

## 7. Analyzer Processing Flow

1. Load the dictionary.
2. Load finite-state transitions.
3. Load allomorph mappings.
4. Read input lines.
5. Convert Kannada Unicode input to WX notation.
6. Handle punctuation, symbols and numerals.
7. Perform dictionary and suffix analysis.
8. Validate applicable finite-state transitions.
9. Generate morphological analysis output.

## 8. Source and Experiment Files

| File | Purpose |
| --- | --- |
| morph_kan.pl | Final optimized analyzer |
| morph_kan_original.pl | Original baseline analyzer |
| morph_kan_optimized_p1.pl | Dictionary loader experiment |
| morph_kan_optimized_p2.pl | Sorted dictionary and binary search experiment |
| benchmark1.pl | Dictionary and multicore lookup benchmarks |
| scripts/time_analyzers.pl | End-to-end analyzer benchmark |
| scripts/lookup_isolated_benchmark.pl | Isolated lookup benchmark |
| scripts/parallel_analyzer_benchmark.pl | Parallel whole-analyzer benchmark |
| scripts/analyze_results.py | Analysis of initial experiments |
| scripts/analyze_new_results.py | Analysis of later experiments |
| scripts/build_report.py | Benchmark report generation |
| scripts/make_figures.py | Research figure generation |
| scripts/make_figures_bw.py | Black-and-white research figures |
| scripts/env_snapshot_linux.sh | Linux environment recording |
| scripts/env_snapshot_windows.ps1 | Windows environment recording |

The original and experimental implementations are
retained for research reproducibility.

They are not replacements for the recommended
production-use analyzer, morph_kan.pl.

## 9. Recorded Research Results

Whole-program performance for 100 test words
under the quiet-output condition:

| Platform | Original | Optimized | Speedup |
| --- | --- | --- | --- |
| Ubuntu | 6326 ms | 512 ms | 12.36x |
| Windows | 18723 ms | 1023 ms | 18.31x |

The original and optimized analyzers produced
byte-identical output on the supplied test set.

Parallel whole-analyzer performance for 5000 words:

| Platform | Processes | Speedup |
| --- | --- | --- |
| Ubuntu | 8 | 2.22x |
| Windows | 8 | 2.81x |

Parallel speedups are relative to one analyzer
process, not the original unoptimized analyzer.

These are archived research measurements, not
new measurements performed during the handover.

## 10. Recommended Execution Strategy

Use the optimized serial analyzer for ordinary use.

The parallel analyzer experiment demonstrates
potential benefits for larger batches.

The parallel benchmark script is an experimental
benchmark harness, not a general-purpose user
interface for arbitrary input files.

Binary search and Storable experiments are
retained as research implementations.

Binary search was slower than hash lookup when
dictionary loading was excluded.

## 11. Correctness Verification

On Ubuntu, from the repository directory:

    export PERL_HASH_SEED=0
    export PERL_PERTURB_KEYS=0

    perl morph_kan.pl < random_words_100.txt > /tmp/kannada_verify.txt

    cmp /tmp/kannada_verify.txt raw_results/linux_ubuntu_performance/optimized_output.txt

If cmp produces no output and returns exit code
zero, the generated output matches the archived
research output byte for byte.

The handover cleanup was verified against:

- The optimized analyzer before documentation changes.
- The original analyzer.
- The archived Ubuntu research output.

All three outputs contained 2851 bytes and had
the same SHA-256 checksum:

    b85b260332c065b2129f004e765b101b965bc7723b6a67b42b8855238bc5d4b1

The cleaned analyzer produced zero bytes of
standard error output on this test set.

## 12. Research Evidence

The following files and directories retain the
recorded research results:

- raw_results/
- results_summary.csv
- results_new_linux.csv
- results_new_windows.csv
- BENCHMARK_REPORT.md
- figures/
- paper/

Historical measurements and experimental evidence
were not modified during the handover cleanup.

## 13. Known Limitations

- Output equivalence was verified on the supplied
  100-word test set, not every possible Kannada word.
- The supplied allomorph mapping resource is empty.
- Parallel experiments repeat the 100-word list
  to construct larger workloads.
- Performance depends on hardware, Perl version,
  workload and operating environment.
- The parallel benchmark is intended for research
  evaluation rather than direct end-user deployment.

## 14. Maintenance

When modifying the analyzer in the future:

1. Preserve a copy of the verified implementation.
2. Retain the dictionary and FSA resource versions.
3. Check Perl syntax after changes.
4. Compare outputs against archived test results.
5. Test additional representative Kannada inputs.
6. Record changes separately from historical results.

The archived experimental implementations should
remain available for research reproducibility.
