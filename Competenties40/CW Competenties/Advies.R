# load packages
library(tidyverse)

# set wd
path <- "G:\\Shared Drives\\R&D\\Werkbestanden R&D\\instrumenten\\Career\\2. e2e\\Kwadranten e2e\\Competenties40\\CW Competenties"
setwd(path)


# source Ixly functions
source("G:/Shared drives/R&D/Werkbestanden R&D/Interne projecten/Project competentiematrix herijken/2024/FunctiesRnD.R")

# function for reading and processing raw scores csv file
read_raw_scores <- function(filename, change_names = TRUE){
  
  # read .csv file
  ruwe_scores <- read.csv(file = filename, row.names = 1, sep = ';')
  
  # change rownames to lowercase
  rownames(ruwe_scores) <- tolower(rownames(ruwe_scores))
  
  # transpose df
  ruwe_scores <- data.frame(t(ruwe_scores))
  
  # change two column names
  if (change_names){
    names(ruwe_scores)[names(ruwe_scores) == "sociaalontspannen"] <- "sociaal_ontspannen"
  }
  
  return(ruwe_scores)
}

# function for reading and processing matrix
read_matrix <- function(filename){
  
  # read matrix from file, transpose and remove obsolete 30th column
  matrix <- data.frame(read.csv(file = filename, row.names = 1, sep = ','))
  
  # change rownames of new matrix so that they conform to rownames of raw scores
  colnames(matrix) <- sub(".*\\.", "", colnames(matrix))
  
  # set rownames of matrix to first column as this is expected by E2Emaken function
  matrix$ID <- rownames(matrix)
  matrix <- matrix[, c("ID", setdiff(names(matrix), "ID"))]
  
}

# load new matrix
new_matrix <- read_matrix(filename = "competentiescores_cw.csv")

############ Advies WPV #################
ruwe_scores_Advies <- read_raw_scores(filename = "Ruwe scores_Advies.csv")
ruwe_scores_Advies <- ruwe_scores_Advies[, 26:ncol(ruwe_scores_Advies)]

## These values do not count in new competence matrix, thus need to be excluded here
ruwe_scores_Advies <- ruwe_scores_Advies[, !names(ruwe_scores_Advies) %in% c(
  "financiele_beloning",
  "waardering_en_erkenning",
  "fysiek_actief_zijn"
)]



# calculate competency scores
competency_scores_Advies <- E2Emaken(data = ruwe_scores_Advies, competentieMatrix = new_matrix, begin_afkap = "10",
                                     begin_afrond = TRUE, eind_afkap = TRUE, eind_afrond = TRUE, output_score = 100)


# Export competentiescores for Advies norm groups as .csv. First, transpose both df's
competency_scores_Advies_output <- data.frame(t(competency_scores_Advies))

colnames(competency_scores_Advies_output) <- c("L", "R", "LR", "RL", "ZZ")
competency_scores_Advies_output$Competentie <- rownames(competency_scores_Advies_output)
competency_scores_Advies_output <- competency_scores_Advies_output[, c(ncol(competency_scores_Advies_output), 1:(ncol(competency_scores_Advies_output) - 1))]
competency_scores_Advies_output$Competentie <- sub(".*?\\.", "", competency_scores_Advies_output$Competentie)

write.table(
  competency_scores_Advies_output,
  file = "CompetentiescoresCW_Advies40.csv",
  sep = ",",
  row.names = FALSE
)
