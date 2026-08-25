## DISTRIBUTED MULTI-BRANCH BANKING SYSTEM

A Robust, enteprise-grade Python application simulating a centralized core banking infrestructure connected to distributed branch node and self-service ATM terminals.

## Architectural Overview
This system models a real-world retail banking network. A central core database manages primary ledgers and accounts, while individual branch interfaces and ATM endpoints process local transactions, manage cash balances, and enforce role-based access security.

## Core Features

## Central Bank & Branch Management
**Multi-Branch Operations:** Support for distinct branch locations, each tracking localized cash vaults and active terminals.
**Inter-Branch Transfers:** Atomic transaction routing for transfers between accounts located across different branches.

## ATM & Terminal Simulation
**Card Authentication:** Secure PIN verification paired with session management.
**Cash Despenser Tracking:** Vault balance monitoring to prevent withdrawals exceeding physical terminal reserves.
**Transaction Receipts:** Generation of structured transaction logs including terminal ID, branch code, timestamp, and updated balances.

## Security & Access Control
**Role-Based Access Control:** Distinct permissions tiers for **Customers**, **Branch Tellers**, and **System Administrators**.
**Credential Encryption:** Hashed password and PIN storage using 'bycrpt'.
**Audit Logging:** Immutable record tracking for all financial operations and administrative overrides.

# Tech Stack & Dependencies
**Language:** python 3.11+
**API Framework:** FastAPI
**Database:** PostgreSQL
**ORM / Data Access:** SQLAlchemy & Pydantic
**Security:** Bcrypt, PyJWT
**Testing:** Pytest

