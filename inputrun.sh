#!/bin/bash
pathName=$1
pathInput=$2
dirName=$(dirname $pathName)
fileNameExt=$(basename $pathName)
fileName=${fileNameExt%.*}
folder="gen/"
mkdir -p $folder
fileComp=$dirName"/"$fileName.c
fileOut=$folder$fileName
gcc ${fileComp} -o ${fileOut} -std=c11 -pedantic -Wextra -lm -g
if [ $? -eq 1 ];
then
        echo COMPILING FAILED
else
        ./$fileOut < $pathInput
        echo Finished with exit code: $?
fi