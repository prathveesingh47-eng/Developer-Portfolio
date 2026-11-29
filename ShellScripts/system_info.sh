#!/bin/bash

echo "===== SYSTEM INFORMATION ====="

echo "Computer Name:"
hostname

echo "Linux Version:"
uname -r

echo "Memory Information:"
free -h

echo "Disk Information:"
df -h
