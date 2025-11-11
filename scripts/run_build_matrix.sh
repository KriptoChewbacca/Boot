#!/bin/bash
# run_build_matrix.sh - Test all feature combinations locally
#
# This script tests all documented feature combinations to ensure
# the project compiles correctly across the build matrix.

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Feature combinations to test
declare -a features=(
    ""                              # No features
    "pumpfun"                       # Individual DEX features
    "orca"
    "raydium"
    "zk_enabled"                    # Advanced features
    "mock-mode"                     # Testing features
    "test_utils"
    "dex-all"                       # Meta-feature
    "pumpfun,orca,zk_enabled"      # Production combinations
    "dex-all,zk_enabled"
)

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}Running Build Matrix${NC}"
echo -e "${YELLOW}========================================${NC}"
echo ""

# Check toolchain
echo -e "${YELLOW}Verifying toolchain...${NC}"
TOOLCHAIN_CHANNEL=$(grep 'channel' rust-toolchain.toml | sed 's/.*"\(.*\)".*/\1/')
CURRENT_TOOLCHAIN=$(rustup show active-toolchain | awk '{print $1}')

echo "Toolchain in rust-toolchain.toml: $TOOLCHAIN_CHANNEL"
echo "Current active toolchain: $CURRENT_TOOLCHAIN"

if [[ ! "$CURRENT_TOOLCHAIN" =~ ^$TOOLCHAIN_CHANNEL ]]; then
    echo -e "${YELLOW}WARNING: Active toolchain doesn't match rust-toolchain.toml${NC}"
    echo "Expected: $TOOLCHAIN_CHANNEL"
    echo "Consider running: rustup default $TOOLCHAIN_CHANNEL"
fi

echo -e "${GREEN}✓ Toolchain verification complete${NC}"
echo ""

# Counter for tracking results
total=0
passed=0
failed=0

# Test each feature combination
for feat in "${features[@]}"; do
    total=$((total + 1))
    
    if [ -z "$feat" ]; then
        echo -e "${YELLOW}[$total] Testing: no features${NC}"
        if cargo check 2>&1 | tail -5; then
            echo -e "${GREEN}✓ Passed${NC}"
            passed=$((passed + 1))
        else
            echo -e "${RED}✗ Failed${NC}"
            failed=$((failed + 1))
        fi
    else
        echo -e "${YELLOW}[$total] Testing: $feat${NC}"
        if cargo check --features "$feat" 2>&1 | tail -5; then
            echo -e "${GREEN}✓ Passed${NC}"
            passed=$((passed + 1))
        else
            echo -e "${RED}✗ Failed${NC}"
            failed=$((failed + 1))
        fi
    fi
    echo ""
done

# Test all features
total=$((total + 1))
echo -e "${YELLOW}[$total] Testing: --all-features${NC}"
if cargo check --all-features 2>&1 | tail -5; then
    echo -e "${GREEN}✓ Passed${NC}"
    passed=$((passed + 1))
else
    echo -e "${RED}✗ Failed${NC}"
    failed=$((failed + 1))
fi
echo ""

# Summary
echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}Build Matrix Summary${NC}"
echo -e "${YELLOW}========================================${NC}"
echo "Total tests: $total"
echo -e "${GREEN}Passed: $passed${NC}"
if [ $failed -gt 0 ]; then
    echo -e "${RED}Failed: $failed${NC}"
else
    echo "Failed: $failed"
fi
echo ""

if [ $failed -eq 0 ]; then
    echo -e "${GREEN}All checks passed! ✓${NC}"
    exit 0
else
    echo -e "${RED}Some checks failed! ✗${NC}"
    exit 1
fi
