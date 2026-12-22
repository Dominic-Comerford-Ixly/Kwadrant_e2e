# Script to compute a kwadranten-e2e based on two objects containing competency scores
import pandas as pd

from kwadrant_functions import list_to_relative_percentage_list, divide_lists_in_matrix_new, divide_lists_in_matrix_new_diff, list_to_relative_percentage_list_correction

# WPV en Zelfcomp
data_wpv = pd.read_csv('competentiescores_wpv_advice.csv', sep = ';')
data_cw = pd.read_csv('competentiescores_cw_advice.csv', sep = ';')

# set row names as first column in cw df
#data_cw = data_cw.reset_index()

data_wpv.columns = ['schaal', 'L', 'R', 'LR', 'RL', 'ZZ']
data_cw.columns = ['schaal', 'L', 'R', 'LR', 'RL', 'ZZ']

print(data_wpv.head(29))
print(data_cw.head(29))

##################### WPV & CW #####################
# select pattern
pattern = 'RL'

# convert specific pattern to dictionary
wpv_competentiescores = data_wpv.set_index('schaal')[pattern].to_dict()
cw_competentiescores = data_cw.set_index('schaal')[pattern].to_dict()

# convert scores to relative percentages
wpv_scores = list_to_relative_percentage_list_correction(wpv_competentiescores)
cw_scores = list_to_relative_percentage_list_correction(cw_competentiescores)

# divide list in matrix
competentie_analyses_new = divide_lists_in_matrix_new(wpv_scores, cw_scores, 2)
competentie_analyses_new_diff = divide_lists_in_matrix_new_diff(wpv_scores, cw_scores, 2)

# create list per kwadrant-category. Also sort lists
risico_unsorted = competentie_analyses_new[1][1]
risico_sorted = dict(sorted(risico_unsorted.items(), key = lambda item: item[1], reverse = False))
risico = list(risico_sorted.keys())

valkuil_unsorted = competentie_analyses_new_diff[2][1]
valkuil_sorted = dict(sorted(valkuil_unsorted.items(), key = lambda item: item[1], reverse = True))
valkuil = list(valkuil_sorted.keys())

uitdaging_unsorted = competentie_analyses_new_diff[1][2]
uitdaging_sorted = dict(sorted(uitdaging_unsorted.items(), key = lambda item: item[1], reverse = True))
uitdaging = list(uitdaging_sorted.keys())

energie_unsorted = competentie_analyses_new[2][2]
energie_sorted = dict(sorted(energie_unsorted.items(), key = lambda item: item[1], reverse = True))
energie = list(energie_sorted.keys())

#print results
print({'uitdaging':uitdaging_sorted})
print({'energie':energie_sorted})
print({'risico':risico_sorted})
print({'valkuil':valkuil_sorted})

# create df for export
results = pd.DataFrame({'risico':pd.Series(risico_sorted),'energie':pd.Series(energie_sorted),
                        'uitdaging':pd.Series(uitdaging_sorted), 'valkuil': pd.Series(valkuil_sorted)})

print(results)
results.to_csv(f'cw_wpv_advice_{pattern}.csv', sep=';', index=True, encoding='utf-8')

##################### WPV & ZELFCOMP #####################