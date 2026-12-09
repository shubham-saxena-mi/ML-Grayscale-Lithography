import os
from data_preprocessing import load_data
from data_preprocessing import get_height
from data_preprocessing import rename_columns
from data_preprocessing import get_lateral_dist
from visualization import plot_profile, plot_profile_with_spline, save_plot
from data_preprocessing import drop_redundant_columns
from profile_processing import remove_wafer_bow
from visualization import plot_wafer_bow_removed


root_folder = 'code'                      #'C:/Users/Saxena/code/'
data_folder = 'data'
path_to_save_plot = 'visualizations' 

for root, _, files in os.walk(os.path.join(root_folder,data_folder)): # gets inside the sample folder
        for file in files: # iterates over the csv files in the folder
            file_path = os.path.join(root, file)

            data = load_data(file_path)
            data = drop_redundant_columns(data)
            data = rename_columns(data)
            x = get_lateral_dist(data)
            y = get_height(data)

            plot_name = f'{file.split('.')[0]}'

            #initial plotting
            fig, ax = plot_profile(x, y)
            path_to_save = os.path.join(root_folder, path_to_save_plot)
            os.makedirs(path_to_save, exist_ok=True)
            save_plot(fig, f'{path_to_save}/{plot_name}.png')

            y_no_bow, spline, x0, xm, x1, y0, ym, y1, peaks_indices = remove_wafer_bow(x, y)
            plot_profile_with_spline(ax, x, y, spline, x0, xm, x1, y0, ym, y1, peaks_indices)
            save_plot(fig, f'{path_to_save}/{plot_name}_bow_spline.png')
            plot_wafer_bow_removed(x, y, y_no_bow)
            save_plot(fig, f'{path_to_save}/{plot_name}_no_bow.png')


