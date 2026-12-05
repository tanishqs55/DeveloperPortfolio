#!/bin/bash

# Author: Tanishq Verma
# Purpose: Display system information report

echo "======================================"
echo "       SYSTEM INFORMATION REPORT"
echo "======================================"

echo "Name: Tanishq Verma"
echo "Roll Number: 2601410079"
echo "Date: $(date)"

echo
echo "CPU INFORMATION:"
echo "CPU Model: $(lscpu | grep 'Model name' | head -1 | cut -d ':' -f2 | xargs)"
echo "CPU Cores: $(lscpu | grep '^Core(s) per socket:' | awk '{print $4}') physical cores per socket"
echo "Logical CPUs: $(nproc)"

echo
echo "MEMORY INFORMATION:"
free -h | awk '/^Mem:/ {print "Total Memory: " $2 "\nUsed Memory: " $3}'

echo
echo "TOP 3 PROCESSES BY CPU USAGE:"
ps -eo pid,comm,%cpu --sort=-%cpu | head -4

echo
echo "======================================"
echo "Report generated successfully."
echo "======================================"
