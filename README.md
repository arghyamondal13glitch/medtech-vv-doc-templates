# MedTech & Optical Instrumentation V&V Documentation Templates

Reusable, blank starter templates for **MedTech, biomedical, and optical instrumentation Verification & Validation (V&V)**, quality checks, and technical documentation workflows.

> **Note:** These are **100% generic, blank templates** created independently for portfolio and engineering reuse. They contain zero proprietary company data, SOPs, or customer records.

---

## Included Templates (`templates/`)

| File | Document Type | Typical Use |
|---|---|---|
| `01_IQ_Checklist.md` | Installation Qualification (IQ) | Verify hardware, software, power, safety, and environmental readiness after install |
| `02_OQ_Test_Protocol.md` | Operational Qualification (OQ) | Execute pass/fail functional tests with expected vs. actual evidence capture |
| `03_Preventive_Maintenance_SOP.md` | Preventive Maintenance (PM) SOP | Routine optical cleaning, alignment checks, safety verification, and calibration log |
| `04_Requirements_Traceability_Matrix.md` | Requirements Traceability Matrix (RTM) | Link each system requirement to design modules, test IDs, and verification status |
| `05_Deviation_NCR_Report.md` | Deviation / Non-Conformance Report (NCR) | Record anomalies, root-cause investigation, corrective actions, and retest sign-off |

---

## Export Formatted `.docx` Copies

```bash
pip install -r requirements.txt
python generate_docx_templates.py
```

Generates ready-to-fill Word documents (`.docx`) inside `outputs/`.

---

## Author

**Arghya Mondal** — Electrical & Laser Technology Engineer  
[LinkedIn](https://www.linkedin.com/in/arghyamonelecengg) · arghyamondal13@gmail.com
