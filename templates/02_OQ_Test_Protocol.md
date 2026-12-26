# Operational Qualification (OQ) Test Protocol

| Field | Entry |
|---|---|
| Document ID | `OQ-TEMPLATE-001` |
| Revision | `1.0` |
| System Under Test | `<Instrument / Software vX.Y>` |
| Reference IQ Doc | `<IQ ID>` |
| Test Date | `<YYYY-MM-DD>` |
| Tester | `<Name>` |

---

## Test Execution Table

| Test ID | Function Tested | Procedure Summary | Acceptance Criteria | Actual Result | Pass / Fail | Evidence Ref |
|---|---|---|---|---|---|---|
| OQ-01 | Power-on self-test | Boot instrument and launch control app | Zero fatal errors; ready status shown | | `[ ] Pass  [ ] Fail` | |
| OQ-02 | Sensor / camera live preview | Start live acquisition at nominal exposure | Stable frame updates; no dropped UI events | | `[ ] Pass  [ ] Fail` | |
| OQ-03 | ROI & coordinate mapping | Define known ROI and verify cursor mapping | Round-trip offset error ≤ `<tol>` px | | `[ ] Pass  [ ] Fail` | |
| OQ-04 | Calibration routine | Run reference target calibration | Fit residual RMSE ≤ `<limit>`; file reloads cleanly | | `[ ] Pass  [ ] Fail` | |
| OQ-05 | Safety interlock / abort | Trigger abort / limit condition during run | Output/motion stops immediately; safe state restored | | `[ ] Pass  [ ] Fail` | |
| OQ-06 | Data & report export | Save raw image, metadata, and report | Files open without corruption; timestamps match | | `[ ] Pass  [ ] Fail` | |

## Summary & Deviations

- Total tests executed: `<N>` | Passed: `<N>` | Failed: `<N>`
- Linked Deviation / NCR IDs (if any): `<None / ID>`

| Role | Name | Signature | Date |
|---|---|---|---|
| Executed By | | | |
| Reviewed By | | | |
