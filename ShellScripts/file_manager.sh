#!/bin/bash

echo "===== FILE MANAGEMENT ====="

echo "Current Directory:"
pwd

echo "Files and Folders:"
ls -lh

echo "Number of Files:"
find . -maxdepth 1 -type f | wc -l

echo "File Management Completed!"
