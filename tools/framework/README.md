# Generator Framework SDK

## Overview
This framework provides the core building blocks for scaffolding tools and
modules within the Financial Intelligence Platform.

## Architecture
- **Models**: State representations (`Feature`, `Project`, `ExecutionReport`).
- **Base**: Interfaces following SOLID principles.
- **Engine**: Concrete implementations for rendering, registry tracking, and I/O.

## Usage
Generators should inherit from `BaseGenerator` and assemble engines to
produce standardized output without duplicating common operations.

