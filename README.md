# Axiom

**A modular, privacy-first platform for financial reconciliation and business automation.**

> Currently under active development.

## Overview

Axiom is a Python-based automation platform designed to simplify financial, administrative, and accounting workflows.

Its modular architecture allows new functionalities to be developed and integrated independently, enabling the platform to adapt to different business requirements without modifying its central processing engine.

The project is initially focused on spreadsheet reconciliation, with plans to expand into banking reconciliation, document processing, and financial reporting.

## Core Principles

- **Modularity:** Independent, reusable processing modules.
- **Privacy by design:** All client data is processed locally.
- **Customizability:** Configurable workflows and validation rules.
- **Extensibility:** New functionalities can be integrated without rebuilding the core.
- **Internationalization:** Support for different currencies, date formats, and business requirements.

## System Architecture

```mermaid
flowchart TD
    UI[User Interface] --> INPUT[Input Files]
    UI --> CONFIG[Client Configuration]

    INPUT --> CORE[Processing Engine]
    CONFIG --> CORE

    CORE <--> M1[Spreadsheet Reconciliation]
    CORE <--> M2[Bank Reconciliation]
    CORE <--> M3[Future Modules]

    CORE --> OUTPUT[Output Processor]
    OUTPUT --> REPORT[Reports and Results]
    OUTPUT --> UI
```

### Input Layer

Responsible for receiving files, processing parameters, and customer preferences.

### Core Engine

Responsible for:

- Loading local configurations.
- Performing general validation.
- Selecting enabled modules.
- Coordinating module execution.
- Consolidating processing results.

### Processing Modules

Independent components that implement a shared communication contract.

Each module is responsible for its own business rules, specific validations, and processing logic.

### Output Layer

Responsible for organizing results, generating reports, and displaying errors, warnings, and pending requirements.

## Minimum Viable Product

The first version of Axiom will focus on spreadsheet reconciliation.

### Spreadsheet Reconciliation

- [ ] Import CSV and XLSX files.
- [ ] Select matching columns.
- [ ] Support different column names.
- [ ] Identify matching records.
- [ ] Identify missing records.
- [ ] Detect duplicate records.
- [ ] Detect value discrepancies.
- [ ] Generate reconciliation summaries.
- [ ] Export results to Excel.

## Project Structure

```text
axiom/
├── core/
│   ├── contracts.py
│   ├── config.py
│   ├── validator.py
│   └── engine.py
├── modules/
│   └── spreadsheet_reconciliation.py
├── config/
├── tests/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application and processing |
| Pandas | Data manipulation and reconciliation |
| OpenPyXL | Excel file processing |
| JSON | Local configuration storage |
| Pytest | Automated testing |
| Git | Version control |

## Development Roadmap

### Phase 1 — Core Foundation

- [ ] Define universal module contracts.
- [ ] Implement configuration management.
- [ ] Implement general validation.
- [ ] Develop the processing engine.
- [ ] Test independent module execution.

### Phase 2 — Spreadsheet Reconciliation

- [ ] Implement file importing.
- [ ] Develop record matching algorithms.
- [ ] Implement discrepancy detection.
- [ ] Generate reconciliation reports.

### Phase 3 — User Experience

- [ ] Develop a graphical user interface.
- [ ] Implement customer configuration controls.
- [ ] Improve error handling and feedback.
- [ ] Package the application for local installation.

### Phase 4 — Expansion

- [ ] Bank statement reconciliation.
- [ ] Financial report automation.
- [ ] Document reconciliation.
- [ ] Multi-currency support.
- [ ] Additional processing modules.

## Data Privacy

Axiom is designed to operate locally on the customer's device.

By default, no customer documents, financial records, configurations, or processing results are transmitted to external servers.

## Author

Developed by **Weslei Ventura**.

## License

All rights reserved.