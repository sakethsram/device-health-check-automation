#!/bin/bash
clear
echo "======================================"
echo "Starting Full Automated Test Workflow"
echo "======================================"

# Run reset
echo "Phase 1: Resetting previous outputs..."
echo "--------------------------------------"
./cleanup.sh

echo ""
echo "--------------------------------------"
echo "Phase 2: Running tests..."
echo "--------------------------------------"
./run_workflow.sh

echo "======================================"
echo "Full workflow completed successfully!"
echo "======================================"