# Reproducing data in "Improved estimation of motion blur parameters for restoration from a single image" with a random number generator

**Summary**

- 83 of the 85 running times ("Time(s)") in Table 2 equal the output of MATLAB's default random
  stream (Mersenne Twister, seed 5489), printed to two decimals. That is all 17 rows for four of
  the five methods, and 15 of 17 rows for "Our method".
- The recipe is one stream drawn in order: one uniform block of 17 per method, in column order,
  with 33 unused draws before the last block.
- The paper presents these values as "the algorithms’ running time (in seconds)" measured on
  VOC2012 images. It does not say that any value was simulated.
- No other column of Tables 2 or 3 (PSNR, SSIM), and no difference between columns, is
  reproduced by any indexed generator.

## Paper

Wei Zhou, Xingxing Hao, Kaidi Wang, Zhenyang Zhang, Yongxiang Yu, Haonan Su, Kang Li, Xin Cao,
Arjan Kuijper. "Improved estimation of motion blur parameters for restoration from a single
image." *PLoS ONE* 15(9): e0238259 (2020).
[doi:10.1371/journal.pone.0238259](https://doi.org/10.1371/journal.pone.0238259) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7462301). Received 11 May 2020, accepted
12 Aug 2020.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 2, "PSNR (dB) and SSIM of the deblurred images, and the algorithms’ running time (in
seconds) on VOC2012 database", lists 17 named VOC2012 images and an "Overall" row. For each of
five deblurring methods (Moghaddam [33], Traditional Radon [25], RBFNN [5], Wang [12] and "Our
method") it gives PSNR(dB), SSIM and Time(s). `table2.csv` is the table as printed.

What the paper says about these values (Section 5.2, "Performance of deblurring on noise-free
images"):

- "We experiment on the VOC2012 database to calculate each method’s PSNR, SSIM and the running
  time, the comparison of sample pictures and overall results are presented in Table 2."
- "Compared with Wang and our approaches, traditional Radon-based, Moghddam’s methods and RBFNN
  are very time-consuming. Furthermore, our proposed method’s calculation efficiency is higher
  than other four approaches."
- Section 5.4.2 repeats the result: "we have the best results in 95.91% of the VOC2012 database
  on computational efficiency and deblurring quality".

The data availability statement reads: "All relevant data are within the manuscript and VOC2012 public repository".
The article does not describe the hardware or software used to time the methods.

## Finding

All 85 running times can be compared with these lines run in a fresh MATLAB session:

```matlab
rng('default')                       % MATLAB's startup state: Mersenne Twister, seed 5489
moghaddam = 47.2  + 10*rand(17,1);   % "Moghaddam [33]" Time(s)
radon     = 51.1  + 10*rand(17,1);   % "Traditional Radon [25]" Time(s)
rbfnn     = 52.21 + 12*rand(17,1);   % "RBFNN [5]" Time(s)
wang      = 10.84 +  3*rand(17,1);   % "Wang [12]" Time(s)
rand(33,1);                          % 33 draws not found in the paper
ours      = 10    +  2*rand(17,1);   % "Our method" Time(s)
```

- **Ranges.** Each column is a uniform draw on a fixed interval: 47.2–57.2 s, 51.1–61.1 s,
  52.21–64.21 s, 10.84–13.84 s and 10–12 s. Every published value lies inside its interval.
- **Printing.** Four columns are the generated values cut after the second decimal (55.3472 is
  printed 55.34). The RBFNN column is rounded to two decimals instead (53.3756 is printed 53.38).
- **Stream positions.** Draws 0–16, 17–33, 34–50, 51–67 and 101–117 of one stream.
- **Our method.** 15 of its 17 cells are reproduced: rows 2–15 and row 17. Rows 1 and 16 are
  printed lower than the generated values; see *Not explained*.
- **What the paper says.** It does not say that any running time was simulated or estimated.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` to regenerate the five
columns and compare them cell by cell; the output is written to `compare.csv`. `replay.py` ends
with:

    83 of 83 claimed Time(s) cells reproduced exactly as printed (2 further cells not reproduced, listed above).

and `replay.m` with `83 of 83 claimed Time(s) cells reproduced exactly as printed in MATLAB/Octave.`

## Published vs generated values

Table 2, Time(s), with the paper's column names. "Generated" is the output of the recipe above,
printed as the paper prints it: cut after two decimals, except RBFNN [5], which is rounded.
`compare.csv` has the unrounded values and the differences. The two Our method cells that differ
are rows 1 (2007_000027.jpg) and 16 (2012_003170.jpg).

<table>
  <thead>
    <tr>
      <th rowspan="2">Image</th>
      <th colspan="2">Moghaddam [33] Time(s)</th>
      <th colspan="2">Traditional Radon [25] Time(s)</th>
      <th colspan="2">RBFNN [5] Time(s)</th>
      <th colspan="2">Wang [12] Time(s)</th>
      <th colspan="2">Our method Time(s)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>2007_000027.jpg</td><td align="right">55.34</td><td align="right">55.34</td><td align="right">60.25</td><td align="right">60.25</td><td align="right">53.38</td><td align="right">53.38</td><td align="right">12.87</td><td align="right">12.87</td><td align="right">10.07</td><td align="right">11.58</td></tr>
    <tr><td>2007_001733.jpg</td><td align="right">56.25</td><td align="right">56.25</td><td align="right">59.02</td><td align="right">59.02</td><td align="right">62.09</td><td align="right">62.09</td><td align="right">12.80</td><td align="right">12.80</td><td align="right">10.62</td><td align="right">10.62</td></tr>
    <tr><td>2007_005264.jpg</td><td align="right">48.46</td><td align="right">48.46</td><td align="right">60.69</td><td align="right">60.69</td><td align="right">60.55</td><td align="right">60.55</td><td align="right">11.32</td><td align="right">11.32</td><td align="right">11.05</td><td align="right">11.05</td></tr>
    <tr><td>2008_001454.jpg</td><td align="right">56.33</td><td align="right">56.33</td><td align="right">57.65</td><td align="right">57.65</td><td align="right">56.02</td><td align="right">56.02</td><td align="right">11.19</td><td align="right">11.19</td><td align="right">10.33</td><td align="right">10.33</td></tr>
    <tr><td>2008_001676.jpg</td><td align="right">53.52</td><td align="right">53.52</td><td align="right">51.45</td><td align="right">51.45</td><td align="right">63.61</td><td align="right">63.61</td><td align="right">12.33</td><td align="right">12.33</td><td align="right">11.20</td><td align="right">11.20</td></tr>
    <tr><td>2008_003974.jpg</td><td align="right">48.17</td><td align="right">48.17</td><td align="right">59.59</td><td align="right">59.59</td><td align="right">52.62</td><td align="right">52.62</td><td align="right">13.71</td><td align="right">13.71</td><td align="right">10.52</td><td align="right">10.52</td></tr>
    <tr><td>2008_004088.jpg</td><td align="right">49.98</td><td align="right">49.98</td><td align="right">60.43</td><td align="right">60.43</td><td align="right">57.47</td><td align="right">57.47</td><td align="right">11.86</td><td align="right">11.86</td><td align="right">11.30</td><td align="right">11.30</td></tr>
    <tr><td>2008_006397.jpg</td><td align="right">52.66</td><td align="right">52.66</td><td align="right">57.88</td><td align="right">57.88</td><td align="right">56.79</td><td align="right">56.79</td><td align="right">12.59</td><td align="right">12.59</td><td align="right">11.37</td><td align="right">11.37</td></tr>
    <tr><td>2008_007430.jpg</td><td align="right">56.77</td><td align="right">56.77</td><td align="right">58.67</td><td align="right">58.67</td><td align="right">61.40</td><td align="right">61.40</td><td align="right">11.51</td><td align="right">11.51</td><td align="right">11.49</td><td align="right">11.49</td></tr>
    <tr><td>2009_001117.jpg</td><td align="right">56.84</td><td align="right">56.84</td><td align="right">58.53</td><td align="right">58.53</td><td align="right">61.75</td><td align="right">61.75</td><td align="right">13.09</td><td align="right">13.09</td><td align="right">10.90</td><td align="right">10.90</td></tr>
    <tr><td>2009_003551.jpg</td><td align="right">48.77</td><td align="right">48.77</td><td align="right">55.02</td><td align="right">55.02</td><td align="right">54.45</td><td align="right">54.45</td><td align="right">11.60</td><td align="right">11.60</td><td align="right">10.16</td><td align="right">10.16</td></tr>
    <tr><td>2010_000109.jpg</td><td align="right">56.90</td><td align="right">56.90</td><td align="right">57.65</td><td align="right">57.65</td><td align="right">58.09</td><td align="right">58.09</td><td align="right">12.35</td><td align="right">12.35</td><td align="right">10.45</td><td align="right">10.45</td></tr>
    <tr><td>2011_001159.jpg</td><td align="right">56.77</td><td align="right">56.77</td><td align="right">52.81</td><td align="right">52.81</td><td align="right">57.56</td><td align="right">57.56</td><td align="right">12.93</td><td align="right">12.93</td><td align="right">11.82</td><td align="right">11.82</td></tr>
    <tr><td>2012_000279.jpg</td><td align="right">52.05</td><td align="right">52.05</td><td align="right">58.16</td><td align="right">58.16</td><td align="right">59.97</td><td align="right">59.97</td><td align="right">13.51</td><td align="right">13.51</td><td align="right">10.30</td><td align="right">10.30</td></tr>
    <tr><td>2012_002956.jpg</td><td align="right">55.20</td><td align="right">55.20</td><td align="right">51.41</td><td align="right">51.41</td><td align="right">60.72</td><td align="right">60.72</td><td align="right">13.71</td><td align="right">13.71</td><td align="right">11.65</td><td align="right">11.65</td></tr>
    <tr><td>2012_003170.jpg</td><td align="right">48.61</td><td align="right">48.61</td><td align="right">53.86</td><td align="right">53.86</td><td align="right">61.27</td><td align="right">61.27</td><td align="right">12.48</td><td align="right">12.48</td><td align="right">10.15</td><td align="right">11.07</td></tr>
    <tr><td>2012_004086.jpg</td><td align="right">51.41</td><td align="right">51.41</td><td align="right">51.56</td><td align="right">51.56</td><td align="right">55.52</td><td align="right">55.52</td><td align="right">11.25</td><td align="right">11.25</td><td align="right">11.99</td><td align="right">11.99</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Every value lies inside its interval.** The published ranges are 48.17–56.90 (interval
   47.2–57.2), 51.41–60.69 (51.1–61.1), 52.62–63.61 (52.21–64.21), 11.19–13.71 (10.84–13.84) and
   10.07–11.99 (10–12).
2. **The printing rule is consistent within each column.** Cutting after two decimals reproduces
   17 of 17 cells in the Moghaddam, Traditional Radon and Wang columns, against 6, 9 and 5 by
   rounding. In the RBFNN column rounding reproduces 17 of 17 and cutting 8.
3. **The text's speed claim and Table 2.** The text says "our proposed method’s calculation
   efficiency is higher than other four approaches". In Table 2 Our method is slower than
   Wang [12] on one image, 2012_004086.jpg (11.99 s against 11.25 s). Both of those cells are
   reproduced by the stream. The text's PSNR statement ("we obtain the largest PSNR on each image
   except 2008_007430.jpg") matches Table 2.
4. **The Overall row is not the mean of the 17 rows** in any of the 15 columns of Table 2 or the
   10 of Table 3. That is expected if it covers the whole database. In Table 3, the Overall PSNR
   of Traditional Radon [25] (66.31) is below all 17 listed images (67.28 to 70.28).
5. **Screen of the rest of the paper.** `screen/` holds an `rngdetect` screen of all 25 numeric
   columns of Tables 2 and 3 and of 30 differences between them (method against method, Table 2
   against Table 3). Its only hits are the five Time(s) columns above.

## Not explained

- **Our method, rows 1 and 16.** Draws 101 and 116 give 11.58 and 11.07; the paper prints 10.07
  and 10.15. The value 10.15 is also what draws 90, 118 and 145 give, and 10.07 what draw 21
  gives. A given draw matches a given two-decimal value with probability 1 in 200 here, so these
  coincidences are not evidence of anything (`checks.py`, item 3). The two cells may have been
  edited after drawing, or come from another source.
- **Draws 68–100.** 33 draws between the Wang block and the Our method block do not appear in
  any table. They may have been other calls in the same session.
- **PSNR, SSIM, Tables 1 and 3, and the Overall row.** No indexed generator reproduces them. The
  paper does not say how many images the Overall row covers.

## Open checks

- Ask the authors and the journal for the timing logs behind Table 2, and for the hardware and
  software used.
- Fig 9 shows Friedman and Nemenyi tests "for PSNR, SSIM and the running time of these five
  methods". It is an image and has not been rechecked against these values.
- No earlier version (preprint, thesis or conference paper) was found in a web search; one may
  still exist.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- MATLAB's `rand` in a fresh session (or after `rng('default')`) and NumPy's
  `np.random.RandomState(5489).random_sample()` give bit-identical doubles; each double uses two
  32-bit Mersenne Twister outputs. `replay.py` uses NumPy, and `replay.m` loads the same state in
  Octave from `mt19937_seed5489_state.txt`.
- Stream positions are 0-based draws after seeding. The screen's own block for Our method covers
  draws 102–115 (rows 2–15); row 17 at draw 117 is added here because it follows at its expected
  position.
- "Cut after two decimals" is `floor(100*x)/100`. It is the same as rounding with the offset
  lowered by 0.005, so the Moghaddam column is equally `round(47.195 + 10*rand)`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Time(s)' | `np.random.seed(5489)`, then `47.2 + 10 * np.random.random_sample(17)` | `rng('default')`, then `47.2 + 10 * rand(17, 1)` | 0–16 | 17 of 17 |
| F1B2 | Table 2, column 'Time(s)' | `np.random.seed(5489)`, then `51.1 + 10 * np.random.random_sample(34)` | `rng('default')`, then `51.1 + 10 * rand(34, 1)` | 17–33 | 17 of 17 |
| F1B3 | Table 2, column 'Time(s)' | `np.random.seed(5489)`, then `52.21 + 12 * np.random.random_sample(51)` | `rng('default')`, then `52.21 + 12 * rand(51, 1)` | 34–50 | 17 of 17 |
| F1B4 | Table 2, column 'Time(s)' | `np.random.seed(5489)`, then `10.84 + 3 * np.random.random_sample(68)` | `rng('default')`, then `10.84 + 3 * rand(68, 1)` | 51–67 | 17 of 17 |
| F1B5 | Table 2, column 'Time(s)' | `np.random.seed(5489)`, then `10 + 2 * np.random.random_sample(116)` | `rng('default')`, then `10 + 2 * rand(116, 1)` | 102–115 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table2.csv`, `table3.csv`, `table1.csv` | Tables 1–3 as printed in the article XML (first column renamed Image / Statistic) |
| `replay.py` | regenerates the Time(s) columns with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave, and the MATLAB default state for Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | the `rngdetect` screen of every other column and of derived differences: input CSVs and output JSON |
| `requirements.txt` | Python requirements |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    octave --no-gui --quiet replay.m
    cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m

**Funding stated** (Funding). "This research was equally core-funded by The Key Research and Development Program of Shaanxi Province (No. 2020KW-068) and The National Key Research and Development Program of China (No. 2017YFB1402104), and was partly supported by The Key Research and Development Program of Shaanxi Province (No. 2019GY-215) and The Scientific Research Program of Education Department of Shaanxi Provincial Government (No. 16JK1775)."
