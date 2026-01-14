#!/bin/bash
clear
echo "Starting automated test workflow..."
echo "======================================"

# Run pre-checks
echo "Step 1: Running pre-checks..."
python ssh_executor.py 0
sleep 1

# Start apache2 service
echo "Step 2: Starting apache2 service..."
sudo systemctl start apache2
sleep 1

# Run post-checks
echo "Step 3: Running post-checks..."
python ssh_executor.py 1
sleep 1

# Parse pre-checks outputs
echo "Step 4: Parsing pre-checks outputs..."
python output_parser.py pre_checks_outputs
sleep 1

# Parse post-checks outputs
echo "Step 5: Parsing post-checks outputs..."
python output_parser.py post_checks_outputs
sleep 1

# Stop apache2 service
echo "Step 6: Stopping apache2 service..."
sudo systemctl stop apache2
sleep 1

# Run comparison
echo "Step 7: Running comparison..."
python state_comparator.py

echo "======================================"
echo "Workflow completed!"

echo "Step 8: Generating Excel report..."
python excel_reporter.py
