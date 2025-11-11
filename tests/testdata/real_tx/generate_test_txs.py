#!/usr/bin/env python3
"""Generate test transaction binary files for A3 testing"""

import os

def create_valid_tx_01():
    """Valid transaction with mint at standard offset 64"""
    tx = bytearray(200)
    # Valid mint pubkey (32 random bytes starting at offset 64)
    mint = bytes([
        0x12, 0x34, 0x56, 0x78, 0x9a, 0xbc, 0xde, 0xf0,
        0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88,
        0xaa, 0xbb, 0xcc, 0xdd, 0xee, 0xff, 0x01, 0x02,
        0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0a
    ])
    tx[64:96] = mint
    
    # Add 3 account pubkeys at offsets 96, 128, 160
    for i in range(3):
        offset = 96 + (i * 32)
        account = bytes([
            0xa0 + i, 0xb0 + i, 0xc0 + i, 0xd0, 0xe0, 0xf0, 0x01, 0x02,
            0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0a,
            0x10, 0x20, 0x30, 0x40, 0x50, 0x60, 0x70, 0x80,
            0x90, 0xa0, 0xb0, 0xc0, 0xd0, 0xe0, 0xf0, 0xff
        ])
        tx[offset:offset+32] = account
    
    with open('valid_tx_01.bin', 'wb') as f:
        f.write(tx)
    print("✓ Created valid_tx_01.bin (200 bytes)")

def create_valid_tx_02():
    """Valid transaction with alternative structure"""
    tx = bytearray(300)
    # Valid mint pubkey
    mint = bytes([
        0xfe, 0xdc, 0xba, 0x98, 0x76, 0x54, 0x32, 0x10,
        0x88, 0x77, 0x66, 0x55, 0x44, 0x33, 0x22, 0x11,
        0x00, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77,
        0x88, 0x99, 0xaa, 0xbb, 0xcc, 0xdd, 0xee, 0xff
    ])
    tx[64:96] = mint
    
    # Add 5 accounts
    for i in range(5):
        offset = 96 + (i * 32)
        account = bytes([0x10 + i] * 32)
        tx[offset:offset+32] = account
    
    with open('valid_tx_02.bin', 'wb') as f:
        f.write(tx)
    print("✓ Created valid_tx_02.bin (300 bytes)")

def create_nested_tx_01():
    """Transaction simulating nested instructions"""
    tx = bytearray(500)
    # Valid mint at standard offset
    mint = bytes([
        0x11, 0x11, 0x11, 0x11, 0x22, 0x22, 0x22, 0x22,
        0x33, 0x33, 0x33, 0x33, 0x44, 0x44, 0x44, 0x44,
        0x55, 0x55, 0x55, 0x55, 0x66, 0x66, 0x66, 0x66,
        0x77, 0x77, 0x77, 0x77, 0x88, 0x88, 0x88, 0x88
    ])
    tx[64:96] = mint
    
    # Add accounts at standard offsets
    for i in range(6):
        offset = 96 + (i * 32)
        account = bytes([i * 0x10 + j for j in range(32)])
        tx[offset:offset+32] = account
    
    # Add some "noise" data to simulate nested structure
    tx[300:332] = bytes([0xAA] * 32)
    tx[400:432] = bytes([0xBB] * 32)
    
    with open('nested_tx_01.bin', 'wb') as f:
        f.write(tx)
    print("✓ Created nested_tx_01.bin (500 bytes)")

def create_invalid_tx_01():
    """Transaction with default (all zeros) pubkey"""
    tx = bytearray(200)
    # Leave mint area as zeros (default pubkey)
    # This should be rejected when safe_offsets is enabled
    
    with open('invalid_tx_01.bin', 'wb') as f:
        f.write(tx)
    print("✓ Created invalid_tx_01.bin (default pubkey)")

def create_malformed_tx_01():
    """Malformed transaction (too small)"""
    tx = bytearray(50)
    # Fill with some data but too small to contain mint
    for i in range(50):
        tx[i] = i % 256
    
    with open('malformed_tx_01.bin', 'wb') as f:
        f.write(tx)
    print("✓ Created malformed_tx_01.bin (50 bytes, too small)")

def main():
    print("Generating test transaction files...")
    print()
    
    create_valid_tx_01()
    create_valid_tx_02()
    create_nested_tx_01()
    create_invalid_tx_01()
    create_malformed_tx_01()
    
    print()
    print("Test data generation complete!")
    print()
    print("Files created:")
    for filename in sorted(os.listdir('.')):
        if filename.endswith('.bin'):
            size = os.path.getsize(filename)
            print(f"  {filename:25s} {size:6d} bytes")

if __name__ == '__main__':
    main()
