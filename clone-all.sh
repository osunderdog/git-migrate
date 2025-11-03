
export PROJECT_ID=gcptraining-221417
export REPOSITORY_NAME=AdventOfCode2016

gcloud --format json source repos list | jq '.[].name' | xargs -n 1 gcloud source repos clone
