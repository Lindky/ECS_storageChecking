#!/bin/bash
#SBATCH --job-name=ESCcheck
#SBATCH -p himem
#SBATCH --mem=8G       # total memory need
#SBATCH -c 4 #number of cores

######### Setting #######################
INPUT="s3_project_size_report.csv"
OUTPUT="merged.csv"
MIN_CHILD=5
#########################################

python ./src/post_merge_project.py -i ${INPUT} -o ${OUTPUT} -n ${MIN_CHILD}
