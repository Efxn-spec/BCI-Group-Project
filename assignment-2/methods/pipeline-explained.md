# The pipeline, step by step — what, why, settings, evidence

> **Draft for learning, written with AI help.** Check each statement, rewrite it in your own words for the report, and be ready to answer the oral questions at the end of each step. Numbers come from our own runs (`results/`) unless a reference is given.

Running example: subject S001, run 03 (real left/right fist movement).
- 64 channels × 20 000 samples (125 s at 160 Hz).
- 30 annotations: 15 rest (T0), 8 left (T1), 7 right (T2).

---

## Step 0 — Load the recording and its events (lecturer Ex 1–2)

**What.** `mne.io.read_raw_edf` reads the EDF+ file. The annotation channel gives every cue's onset time and code (T0/T1/T2). We rename channels to standard 10-10 names and attach electrode positions.

**Why.** Every later step needs to know *where* the cues are (to cut trials) and *where* the electrodes are (for spatial maps such as CSP patterns).

**Watch out.**
- **T1/T2 mean different things in different runs.** In runs 3/7/11 they mean left/right fist. In runs 5/9/13 they mean both fists / both feet. Loading the wrong run gives wrong labels with no error message.
- MNE stores volts, not µV.

**Oral questions.**
- What is the sampling rate and the Nyquist frequency? *160 Hz and 80 Hz.*
- How many samples does a 125 s recording have? *125 × 160 = 20 000.*
- What happens to T0 in our baseline? *It is not used. We classify T1 vs T2 only.*

---

## Step 1 — Inspect in three domains (lecturer Ex 3)

**What.**
- **Time domain:** amplitude vs time.
- **Frequency domain:** power spectral density by Welch's method. Split the signal into 2 s windows with 50% overlap, take the FFT of each, average the squared magnitudes. 2 s windows give 0.5 Hz resolution.
- **Time–frequency domain:** spectrogram, the same calculation but without averaging over time.

**Why.** We should look before we filter. The spectrum shows what needs removing: slow drift near 0 Hz, a mains peak at 60 Hz, high-frequency noise. The spectrogram shows *when* it happens.

**Our evidence.** `results/figures/preprocessing_psd_stages.png` (blue line = raw) shows:
- a **small peak at exactly 60 Hz**: mains interference, since the data were recorded in the USA;
- a large rise towards 0 Hz: drift and DC offset.

There is no 50 Hz peak. 50 Hz is the Malaysian mains frequency, so for local recordings we would check for 50 Hz instead.

**Oral questions.**
- Why Welch and not one big FFT? *Averaging over windows reduces the variance of the estimate. The cost is frequency resolution.*
- What sets the frequency resolution? *Window length: Δf = 1 / window length in seconds.*

---

## Step 2 — Mean removal (lecturer Ex 3–7)

**What.** For each channel *c*: x̃ₖ(t) = xₖ(t) − (1/N) Σₜ xₖ(t).

**Why.** EEG amplifiers add a DC offset per channel. Removing it centres each channel on zero, so plots and later filters don't start from a big step.

**Limits.** It removes only a constant. Drift, blinks and muscle activity stay.

---

## Step 3 — Linear detrending (lecturer Ex 3–7)

**What.** Fit a straight line *m·t + b* to each channel by least squares and subtract it (`scipy.signal.detrend`, type "linear").

**Why.** Electrode–skin contact changes slowly during a recording, so the signal can drift. A linear fit removes the overall slope.

**Limits.**
- It removes only a *straight-line* drift. Curved drifts are removed later by the 1 Hz high-pass.
- Detrending also removes the mean, so step 2 is partly redundant. That's still fine for teaching.

---

## Step 4 — 60 Hz notch filter (lecturer Ex 4)

**What.** A second-order IIR notch (`scipy.signal.iirnotch`) at f₀ = 60 Hz with quality factor Q = 30.
- Bandwidth = f₀ / Q = 2 Hz.
- One pass reduces 59–61 Hz by ≥ 3 dB and is about −300 dB (effectively zero) at exactly 60 Hz.

It is applied with `filtfilt`: forwards and then backwards.

**Why filtfilt?** An IIR filter delays different frequencies by different amounts (non-linear phase). Running it backwards cancels the phase shift, so **event timing is preserved** (zero-phase). The magnitude effect is doubled in dB. The price is that it is non-causal: it uses future samples. That's fine offline, but impossible in a real-time BCI.

**Our evidence.** In the orange line of the PSD figure the 60 Hz peak becomes a deep notch, and the rest of the spectrum is unchanged.

**Critical point for the report.** The next step's 1–40 Hz band-pass already reduces 60 Hz by about **62 dB** on its own (measured from MNE's filter design). So for our final 1–40 Hz signal, the notch adds almost nothing. It matters only if we keep frequencies near 60 Hz, for example in gamma-band analysis. We kept it to follow the lecturer's pipeline, and the order (notch before band-pass) is harmless.

**Oral questions.**
- Why Q = 30? *It gives a narrow 2 Hz notch, so neighbouring EEG frequencies are barely touched. A lower Q would remove a wider band.*
- Why 60 and not 50 Hz? *US mains is 60 Hz. The spectrum confirms the peak is at 60 Hz.*

---

## Step 5 — 1–40 Hz band-pass filter (lecturer Ex 5)

**What.** A zero-phase FIR band-pass from MNE (`raw.filter(1, 40)`, firwin design, Hamming window). Settings MNE chose (printed by MNE):

| Setting | Value |
|---|---|
| Lower passband edge / −6 dB cut-off | 1 Hz / 0.5 Hz (transition band 1 Hz) |
| Upper passband edge / −6 dB cut-off | 40 Hz / 45 Hz (transition band 10 Hz) |
| Filter length | 529 taps = 3.3 s |
| Stop-band attenuation | 53 dB (Hamming window) |

In frequency terms, Y(f) = H(f)·X(f). The output spectrum is the input spectrum times the filter's response.

**Why these edges?**
- **1 Hz high-pass** removes remaining slow drift and sweat artefacts.
- **40 Hz low-pass** removes muscle (EMG) noise and anything near mains.
- The band keeps everything motor-related: mu 8–13 Hz and beta 13–30 Hz.

**Why FIR and zero-phase?** A linear-phase FIR filter is always stable, and MNE compensates its delay, so cue times stay correct.

**Our evidence.** In the green line of the PSD figure the spectrum is unchanged from 1 to 40 Hz and falls to about −50 dB by 50 Hz.

**Watch out.**
- **Edge effects.** A 3.3 s filter needs signal on both sides. That's why we filter the **continuous 125 s recording first** and cut trials afterwards, never the reverse.
- The same reason applies to the extra 8–30 Hz version we make for CSP (265 taps = 1.7 s, which would be almost half of a 4 s trial).

**Oral questions.**
- Why is the upper transition band 10 Hz but the lower one only 1 Hz? *MNE's automatic rule makes the transition about 25% of the edge frequency, at least 2 Hz, and limited by 0 Hz and Nyquist. At 1 Hz that limit makes it 1 Hz.*
- What would a causal filter change? *It would delay the signal, shifting the trials relative to the cues.*

---

## Step 6 — Epoch extraction (lecturer Ex 6–7)

**What.**
- Cut a window from **0 to 4 s after every T1/T2 cue**: 4 × 160 + 1 = **641 samples** × 64 channels per trial.
- Label 1 = left fist, 2 = right fist. Each run gives 15 trials, each subject 45.
- No baseline correction (`baseline=None`), because the 1 Hz high-pass has already removed slow offsets.

**Why 0–4 s?** The cue (task period) lasts 4.1 s (from the S001R03 annotations), so the window covers the movement period and stops before the next rest period. The lecturer's script calls it "an illustrative analysis choice". Tuning it (e.g. 0.5–2.5 s) is a natural Final-PMA experiment.

**Data shape for machine learning:** X = (trials, channels, samples) = (435, 64, 641) for our 10 subjects; y = (435,).

---

## Step 7 — Features: what makes left and right different?

**Physiology.** Moving (or imagining moving) one hand **lowers** mu (8–13 Hz) and beta (13–30 Hz) power over the motor cortex on the **opposite** side. This is *event-related desynchronisation*, ERD [Pfurtscheller & Lopes da Silva 1999]. C3 sits over the left motor cortex (right hand), C4 over the right (left hand).

**Our evidence.** `results/figures/actual_power_difference_C3_C4.png` (10 subjects):
- **C4:** right-fist minus left-fist power is **positive** across mu and beta (about +0.5 to +1 dB).
- **C3:** it is mostly **negative**, around 12 Hz and 24–27 Hz.

That is the expected crossed pattern. It is small and varies between people, which explains why accuracy is modest.

### 7a. Band power at C3, Cz, C4 (6 features)

- Welch PSD per trial (1 s windows, so 1 Hz resolution).
- Mean power in 8–13 Hz and 13–30 Hz, then log₁₀.
- The log makes the features closer to Gaussian, which suits LDA.
- Simple, interpretable, directly tied to ERD.

### 7b. Common Spatial Patterns, CSP (4 features) [Ramoser et al. 2000]

- Uses the 8–30 Hz signal.
- CSP finds weightings of all 64 channels (spatial filters **w**). For each filter, the variance (power) of the filtered signal is as **high as possible for one class and as low as possible for the other**.
- Mathematically, solve the generalised eigenvalue problem Σ₁**w** = λ(Σ₁ + Σ₂)**w**, where Σ₁ and Σ₂ are the average covariance matrices of each class.
- Keep 4 filters (MNE ranks them by mutual information). The feature is log(variance) of each filtered trial.
- The lecture in Week 3 covered covariance and CSP. `actual_csp_patterns_S001.png` shows the patterns. For S001 the first one is centred over the right central area, near C4: a motor-cortex source.

**Leakage warning.** CSP *learns from the labels*, so it must be fitted on training trials only. Our scikit-learn `Pipeline` refits CSP inside every fold. Fitting CSP on all data and then cross-validating would leak test information and inflate accuracy. That's Assignment 1's challenge C3 in practice. The CSP figure is fitted on all of S001's trials, **for illustration only**. Its accuracies are not reported anywhere.

---

## Step 8 — Classifier and evaluation

**Classifier: Linear Discriminant Analysis (LDA).**
- Assumes each class is Gaussian with a shared covariance. The decision boundary is a straight line (hyperplane).
- With few trials (30 training trials per fold) and few features (4–6), a simple model is the safe choice. LDA is also the standard partner of CSP in the BCI literature.

**Floor: majority-class classifier.** It shows what "learning nothing" scores: 0.50 here.

**Three evaluation schemes** (all in `run_baseline.py`):

| Scheme | Train on | Test on | Why |
|---|---|---|---|
| **Within-subject, leave-one-run-out** (main) | 2 runs of one subject | the 3rd run | Test trials come from a separate recording block, as in real use. No trial from the same block is in training. |
| Within-subject, shuffled 5-fold | random 80% of the subject's trials | the other 20% | What many papers do. Included to check for inflation (Assignment 1, C3). |
| Cross-subject, leave-one-subject-out | 9 subjects | the 10th | Can a model work for a new person without calibration? (Assignment 1, C2.) |

**Chance level is not 50%.** With 45 trials, random guessing scores ≥ 62% about 5% of the time. We count a subject as "above chance" only if accuracy is above the binomial 95% threshold: 0.62 for 45 trials, 0.63 for 30 [Combrisson & Jerbi 2015]. This is approximate because trials are not fully independent.

**Oral questions.**
- Why not report shuffled 5-fold as the main number? *Trials from the same block share slow drifts. A run-wise split is the honest test of new-session performance. Here the two gave similar results; see the results README.*
- Why does cross-subject band power do as well as within-subject? *It is trained on 9× more trials, and C3/C4 mu/beta power is a fairly generic feature. CSP's 64-channel filters are more person-specific, so CSP drops across subjects.*

---

## References for this document

Verified via Crossref on 2026-12-10.

1. G. Pfurtscheller and F. H. Lopes da Silva, "Event-related EEG/MEG synchronization and desynchronization: basic principles," *Clin. Neurophysiol.*, vol. 110, no. 11, pp. 1842–1857, 1999, doi: 10.1016/S1388-2457(99)00141-8.
2. H. Ramoser, J. Müller-Gerking, and G. Pfurtscheller, "Optimal spatial filtering of single trial EEG during imagined hand movement," *IEEE Trans. Rehabil. Eng.*, vol. 8, no. 4, pp. 441–446, 2000, doi: 10.1109/86.895946.
3. E. Combrisson and K. Jerbi, "Exceeding chance level by chance: The caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy," *J. Neurosci. Methods*, vol. 250, pp. 126–136, 2015, doi: 10.1016/j.jneumeth.2015.01.010.
4. Dataset citations: see [`../dataset.md`](../dataset.md).
