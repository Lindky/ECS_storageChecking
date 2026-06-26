#!/bin/bash
#SBATCH --job-name=ESCcheck
#SBATCH -p himem
#SBATCH --mem=8G       # total memory need
#SBATCH -c 4 #number of cores

######### Do not need to change this info if checking hansen group's bucket#######
ENDPOINT="https://ecs.uhn.ca/"
BUCKET="hansengroup-ecsresgen"
OUTFILE="s3_project_size_report.csv"
#################################################################################

######### set a target file that you would like to check #######################
BASE_PREFIX=""

echo "Project_Path,Total_Objects,Total_Size" > "$OUTFILE"

summarize_prefix() {
    local prefix="$1"

    summary=$(aws --endpoint-url="$ENDPOINT" s3 ls "s3://$BUCKET/$prefix" \
        --recursive --human-readable --summarize)

    objects=$(echo "$summary" | grep "Total Objects" | awk -F': ' '{print $2}')
    size=$(echo "$summary" | grep "Total Size" | awk -F': ' '{print $2}')

    echo "\"s3://$BUCKET/$prefix\",\"$objects\",\"$size\"" >> "$OUTFILE"
}

walk_prefix() {
    local prefix="$1"

    subfolders=$(aws --endpoint-url="$ENDPOINT" s3 ls "s3://$BUCKET/$prefix" | awk '/PRE/ {print $2}')

    if [ -z "$subfolders" ]; then
        summarize_prefix "$prefix"
    else
        for folder in $subfolders; do
            walk_prefix "${prefix}${folder}"
        done
    fi
}

walk_prefix "$BASE_PREFIX"

echo "Report saved to: $OUTFILE"
