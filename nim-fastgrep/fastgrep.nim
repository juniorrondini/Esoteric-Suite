import os, strutils

if paramCount() < 2:
  echo "Usage: fastgrep <needle> <file>"
  quit(1)

let needle = paramStr(1)
let path = paramStr(2)

if not fileExists(path):
  echo "File not found: " & path
  quit(1)

var lineNumber = 0
for line in lines(path):
  inc lineNumber
  if line.contains(needle):
    echo $lineNumber & ": " & line

