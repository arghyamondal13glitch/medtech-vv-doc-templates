# Requirements Traceability Matrix (RTM)

| Field | Entry |
|---|---|
| Document ID | `RTM-TEMPLATE-001` |
| Project / Product | `<System Name>` |
| Version | `<v1.0>` |
| Last Updated | `<YYYY-MM-DD>` |

---

| Req ID | Requirement Description | Source | Design / Module Ref | Test ID(s) | Status | Notes |
|---|---|---|---|---|---|---|
| REQ-001 | System shall acquire and display live frames without freezing operator controls | User Need UN-01 | `acquisition_worker` | OQ-02 | `[ ] Open  [ ] Verified` | |
| REQ-002 | System shall enforce defined safety interlocks before enabling output/motion | Risk Analysis R-02 | `interlock_manager` | OQ-05 | `[ ] Open  [ ] Verified` | |
| REQ-003 | System shall store timestamped calibration parameters and detect missing files | User Need UN-03 | `calibration_store` | OQ-04 | `[ ] Open  [ ] Verified` | |
| REQ-004 | System shall preserve original bit depth during archival image export | User Need UN-04 | `export_service` | OQ-06 | `[ ] Open  [ ] Verified` | |
| REQ-005 | System shall log unexpected exceptions with actionable operator messages | Risk Analysis R-05 | `error_handler` | OQ-01 | `[ ] Open  [ ] Verified` | |
