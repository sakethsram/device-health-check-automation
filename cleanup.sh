#!/bin/bash
clear
echo "Cleaning up old outputs..."
echo "======================================"
echo "Checking for existing report file..."
if [ -f "upgrade_validation_report.xlsx" ]; then
    rm -f upgrade_validation_report.xlsx
    echo "Deleted existing upgrade_validation_report.xlsx"
fi

# Remove post_checks_outputs directory
if [ -d "post_checks_outputs" ]; then
    echo "Removing post_checks_outputs directory..."
    rm -rf post_checks_outputs
else
    echo "post_checks_outputs directory does not exist, skipping..."
fi

# Remove pre_checks_outputs directory
if [ -d "pre_checks_outputs" ]; then
    echo "Removing pre_checks_outputs directory..."
    rm -rf pre_checks_outputs
else
    echo "pre_checks_outputs directory does not exist, skipping..."
fi

# Remove post_checks.json file
if [ -f "post_checks.json" ]; then
    echo "Removing post_checks.json..."
    rm post_checks.json
else
    echo "post_checks.json does not exist, skipping..."
fi

# Remove pre_checks.json file
if [ -f "pre_checks.json" ]; then
    echo "Removing pre_checks.json..."
    rm pre_checks.json
else
    echo "pre_checks.json does not exist, skipping..."
fi

echo "======================================"
echo "Cleanup completed!"