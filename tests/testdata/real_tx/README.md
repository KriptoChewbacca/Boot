# Real Transaction Test Data

This directory contains test transaction data for validating the A3 safe mint extraction implementation.

## Test Files

- `valid_tx_01.bin` - Valid transaction with correct mint at standard offset
- `valid_tx_02.bin` - Valid transaction with mint at alternative offset
- `nested_tx_01.bin` - Transaction with nested instructions (challenges fixed offsets)
- `invalid_tx_01.bin` - Transaction with default pubkey (should be rejected)
- `malformed_tx_01.bin` - Malformed transaction (too small)

## Expected Results

For >95% accuracy requirement:
- Valid transactions should extract mints successfully
- Invalid/malformed transactions should be rejected with proper errors
- No panics should occur during parsing
