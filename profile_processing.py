from scipy.signal import find_peaks
import pandas as pd
import numpy as np


def remove_wafer_bow(x, y):
    distance_samples = get_distance_betn_samples(x)
    peaks_indices = get_peaks_indices(y, distance_samples)
    signal_centre = get_signal_centre(x)
    centre_of_signal = nearest_peak_to_centre(peaks_indices, signal_centre)
    x0, xm, x1, y0, ym, y1 = define_spline_coords(x, y, centre_of_signal)
    coefficients = fit_spline(x0, xm, x1, y0, ym, y1)
    spline = interpolate_spline(coefficients, x)    

    y_no_bow = y.values - spline

    return y_no_bow, spline, x0, xm, x1, y0, ym, y1, peaks_indices


def get_distance_betn_samples(x):
    dx = np.mean(np.diff(x))
    distance_samples = int(0.5 / dx)
    
    return distance_samples


def get_peaks_indices(y, distance_samples):
    peaks_indices,_ = find_peaks(y, distance = distance_samples)

    return peaks_indices


def get_signal_centre(x):
    signal_centre = round(x.shape[0]/2)

    return signal_centre


def nearest_peak_to_centre(peaks_indices, signal_centre):
    idx = (np.abs(peaks_indices - signal_centre)).argmin()

    return peaks_indices[idx]


# def cal_plot_centre(peaks_indices):
#     mid_of_data = round(peaks_indices.shape[0]/2)

#     return mid_of_data


def define_spline_coords(x:pd.Series, y:pd.Series, centre_of_signal:int):
    x0 = x.iloc[0]
    xm = x.iloc[centre_of_signal]
    x1 = x.iloc[-1]

    y0 = y.iloc[0]
    ym = y.iloc[centre_of_signal]
    y1 = y.iloc[-1]

    return x0, xm, x1, y0, ym, y1


def fit_spline(x0, xm, x1, y0, ym, y1):
    coef = np.polyfit([x0,xm,x1],[y0,ym,y1], 2)

    return coef


def interpolate_spline(coef, x):
    spline = np.polyval(coef, x)

    return spline
