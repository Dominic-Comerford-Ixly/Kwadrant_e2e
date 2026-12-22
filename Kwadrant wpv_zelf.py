# Script to compute a kwadranten-e2e based on two objects containing competency scores
import numpy as np
import pandas as pd

from kwadrant_functions import list_to_relative_percentage_list, divide_lists_in_matrix_new, divide_lists_in_matrix_new_diff, list_to_relative_percentage_list_correction

# WPV en Zelfcomp
data_wpv = pd.read_csv('competentiescores_persoonsprofiel.csv', sep = ';')
data_zelfcomp = pd.read_csv('competentiescores_zelfcomp.csv', sep = ';')

# set row names as first column in cw df
data_wpv.columns = ['schaal', 'L', 'R', 'LR', 'RL', 'ZZ']
data_zelfcomp.columns = ['schaal', 'L', 'R', 'LR', 'RL', 'ZZ']

##################### WPV & CW #####################
# select pattern
pattern = 'ZZ'

# convert specific pattern to dictionary
wpv_competentiescores = data_wpv.set_index('schaal')[pattern].to_dict()
zelfcomp_competentiescores = data_zelfcomp.set_index('schaal')[pattern].to_dict()

# convert scores to relative percentages
wpv_scores = list_to_relative_percentage_list_correction(wpv_competentiescores)
zelfcomp_scores = list_to_relative_percentage_list_correction(zelfcomp_competentiescores)

# divide list in matrix
competentie_analyses_new = divide_lists_in_matrix_new(wpv_scores, zelfcomp_scores, 2)
competentie_analyses_new_diff = divide_lists_in_matrix_new_diff(wpv_scores, zelfcomp_scores, 2)

# create list per kwadrant-category. Also sort lists
risico_unsorted = competentie_analyses_new[1][1]
risico_sorted = dict(sorted(risico_unsorted.items(), key = lambda item: item[1], reverse = False))
risico = list(risico_sorted.keys())

uitdaging_unsorted = competentie_analyses_new_diff[2][1]
uitdaging_sorted = dict(sorted(uitdaging_unsorted.items(), key = lambda item: item[1], reverse = True))
uitdaging = list(uitdaging_sorted.keys())

potentie_unsorted = competentie_analyses_new_diff[1][2]
potentie_sorted = dict(sorted(potentie_unsorted.items(), key = lambda item: item[1], reverse = True))
potentie = list(potentie_sorted.keys())

kern_unsorted = competentie_analyses_new[2][2]
kern_sorted = dict(sorted(kern_unsorted.items(), key = lambda item: item[1], reverse = True))
kern = list(kern_sorted.keys())

#print results
print({'uitdaging':uitdaging_sorted})
print({'kern':kern_sorted})
print({'risico':risico_sorted})
print({'potentie':potentie_sorted})

# create df for export
results = pd.DataFrame({'risico':pd.Series(risico_sorted),'kern':pd.Series(kern_sorted),
                        'uitdaging':pd.Series(uitdaging_sorted), 'potentie': pd.Series(potentie_sorted)})

results.to_csv(f'zelfcomp_wpv_{pattern}.csv', sep=';', index=True, encoding='utf-8')

##################### WPV & ZELFCOMP #####################