# Sniffer Test Infrastructure

This directory contains organized tests for the Sniffer module following a layered approach.

## Test Structure

```
tests/
├── unit/           # Unit tests for individual modules
│   ├── prefilter_test.rs
│   ├── extractor_test.rs
│   ├── analytics_test.rs
│   └── security_test.rs
├── integration/    # Integration tests for component interactions
│   ├── stream_sim_test.rs
│   └── backpressure_test.rs
└── stress/         # Stress tests for performance validation
    ├── burst_10k_tx.rs
    ├── pause_resume.rs
    └── cold_start_latency.rs
```

## Running Tests

### Unit Tests
```bash
# Run all unit tests
cargo test --test unit

# Run specific unit test module
cargo test --test prefilter_test
```

### Integration Tests
```bash
# Run all integration tests with multi-threading
cargo test --test integration -- --test-threads=4

# Run specific integration test
cargo test --test stream_sim_test
```

### Stress Tests
```bash
# Stress tests are ignored by default, run explicitly
cargo test --test stress -- --ignored --nocapture

# Run specific stress test
cargo test --test burst_10k_tx -- --ignored --nocapture
```

## Test Annotations

All tests use appropriate annotations for deterministic concurrency testing:

```rust
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
```

This ensures:
- Deterministic test execution
- Proper concurrency validation
- Reproducible results in CI

## Benchmarks

Performance regression detection benchmarks are located in `benches/`:

```bash
# Run all benchmarks
cargo bench

# Run specific benchmark
cargo bench --bench prefilter_bench
```

Benchmarks use criterion for statistical analysis and regression detection.
