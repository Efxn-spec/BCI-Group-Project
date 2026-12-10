"""Shared functions for Assignment 2 (PhysioNet EEG Motor Movement/Imagery dataset).

Processing order (same as the lecturer's Examples 3-7):

    raw EDF -> mean removal -> linear detrend -> 60 Hz notch -> 1-40 Hz band-pass
            -> 0-4 s epochs after each T1/T2 cue (left / right fist)

Each step is its own small function so it can be explained, plotted and
changed on its own. All filtering is offline and zero-phase (the whole
recording is available), which does not shift event timing.
"""
from __future__ import annotations

import re
from pathlib import Path

import mne
import numpy as np
from scipy.signal import detrend, filtfilt, iirnotch, welch
from sklearn.base import BaseEstimator, TransformerMixin

# ---------------------------------------------------------------------------
# Dataset facts
# ---------------------------------------------------------------------------
# Runs that hold a LEFT-vs-RIGHT fist task (mapping from the lecturer's
# Example 7; MNE's eegbci module uses the same one). In these runs:
#   T0 = rest, T1 = left fist, T2 = right fist.
# Other runs use T1/T2 for "both fists" / "both feet", so they are NOT loaded.
LEFT_RIGHT_RUNS = {
    "actual": [3, 7, 11],    # executed (real) fist movement
    "imagined": [4, 8, 12],  # motor imagery of the same movement
}
EVENT_ID = {"T1": 1, "T2": 2}
LABEL_NAMES = {1: "left", 2: "right"}
EXPECTED_SFREQ = 160.0   # Hz, as stated on the PhysioNet dataset page

# ---------------------------------------------------------------------------
# Default settings (each one is justified in methods/pipeline-explained.md)
# ---------------------------------------------------------------------------
NOTCH_HZ = 60.0          # mains frequency in the USA, where the data were recorded
NOTCH_Q = 30.0           # Q = f0 / bandwidth -> about 2 Hz wide at 60 Hz
BAND_HZ = (1.0, 40.0)    # keeps delta..low-gamma, removes drift and high-frequency noise
EPOCH_S = (0.0, 4.0)     # 0-4 s after the cue -> 4 * 160 + 1 = 641 samples
CSP_BAND_HZ = (8.0, 30.0)  # mu + beta: where movement-related ERD/ERS happens
BANDS = {"mu": (8.0, 13.0), "beta": (13.0, 30.0)}

NAME_PATTERN = re.compile(r"S(\d{3})R(\d{2})", re.IGNORECASE)


# ---------------------------------------------------------------------------
# Finding and loading recordings
# ---------------------------------------------------------------------------
def find_recordings(data_root, runs):
    """Return a sorted list of (subject, run, path) for every S###R##.edf under data_root.

    Works with the lecturer's folder layout (S001/S001R03.edf) and with the
    layout MNE creates when it downloads the data.
    """
    found = []
    for path in Path(data_root).rglob("*.edf"):
        match = NAME_PATTERN.fullmatch(path.stem)
        if match and int(match.group(2)) in runs:
            found.append((int(match.group(1)), int(match.group(2)), path))
    return sorted(found)


def load_raw(path):
    """Read one EDF file (64 EEG channels, 160 Hz) with its embedded T0/T1/T2 annotations."""
    raw = mne.io.read_raw_edf(path, preload=True, verbose="ERROR")
    mne.datasets.eegbci.standardize(raw)   # "C3.." -> "C3", "Fc5." -> "FC5"
    raw.set_montage("standard_1005")       # electrode positions, needed for topographic maps
    return raw


# ---------------------------------------------------------------------------
# Preprocessing steps
# ---------------------------------------------------------------------------
def remove_mean(raw):
    """Subtract each channel's average so every channel is centred on 0 V."""
    return raw.apply_function(lambda x: x - x.mean(), picks="eeg")


def remove_linear_trend(raw):
    """Fit a straight line to each channel and subtract it (removes slow linear drift only)."""
    return raw.apply_function(lambda x: detrend(x, type="linear"), picks="eeg")


def notch(raw, freq=NOTCH_HZ, q=NOTCH_Q):
    """Remove narrow mains interference with a 2nd-order IIR notch, run forwards and backwards."""
    b, a = iirnotch(w0=freq, Q=q, fs=raw.info["sfreq"])
    return raw.apply_function(lambda x: filtfilt(b, a, x), picks="eeg")


def bandpass(raw, band=BAND_HZ):
    """Zero-phase FIR band-pass (MNE's firwin design with automatic transition bands)."""
    return raw.filter(band[0], band[1], picks="eeg", method="fir", phase="zero",
                      fir_design="firwin", verbose="ERROR")


def preprocess(raw):
    """Run all four steps on a copy. The input recording is never changed."""
    out = raw.copy()
    remove_mean(out)
    remove_linear_trend(out)
    notch(out)
    bandpass(out)
    return out


def make_epochs(raw, tmin=EPOCH_S[0], tmax=EPOCH_S[1]):
    """Cut one trial per T1/T2 cue. Labels: 1 = left fist, 2 = right fist."""
    events, _ = mne.events_from_annotations(raw, event_id=EVENT_ID, verbose="ERROR")
    return mne.Epochs(raw, events, event_id={"left": 1, "right": 2}, tmin=tmin, tmax=tmax,
                      baseline=None, picks="eeg", preload=True,
                      reject_by_annotation=False, verbose="ERROR")


# ---------------------------------------------------------------------------
# Features
# ---------------------------------------------------------------------------
def log_band_power(X, fs, bands=None):
    """Log10 mean Welch power in each band.

    X has shape (trials, channels, samples). Returns (trials, channels * n_bands).
    1-second Welch segments give 1 Hz frequency resolution.
    """
    bands = bands or BANDS
    freqs, psd = welch(X, fs=fs, nperseg=int(fs), axis=-1)
    powers = [psd[..., (freqs >= lo) & (freqs < hi)].mean(axis=-1) for lo, hi in bands.values()]
    return np.log10(np.stack(powers, axis=-1)).reshape(len(X), -1)


class BandPower(BaseEstimator, TransformerMixin):
    """scikit-learn step: log band power for chosen channels.

    It learns nothing from the training data, so it cannot leak test information.
    """

    def __init__(self, fs=160.0, picks=None, bands=None):
        self.fs = fs
        self.picks = picks
        self.bands = bands

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        if self.picks is not None:
            X = X[:, self.picks, :]
        return log_band_power(X, self.fs, self.bands)
