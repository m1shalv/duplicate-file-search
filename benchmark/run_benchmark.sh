#!/bin/bash

DATASET="/app/benchmark/dataset"

for version in baseline optimized 
do 
	echo "==== $version ===="
	
	for i in {1..7}
	do
		echo "Run $i"

		docker run --rm\
			--cpus="1"\
			--memory="512m"\
			-v "$PWD/benchmark/dataset:$DATASET:ro"\
			duplicate-file-search\
			/usr/bin/time -f 'elapsed=%.3f sec maxRSS=%M KB'\
			python "src/$version.py" benchmark/dataset
	done
done
