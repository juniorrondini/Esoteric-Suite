# COBOL Payroll

A small payroll program in COBOL.

## What it calculates

- Gross pay: hours times hourly rate.
- Fictional tax: 18% of gross pay.
- Net pay: gross pay minus tax.

## Run

With GnuCOBOL installed:

```bash
cobc -x cobol-payroll/payroll.cob -o payroll
./payroll
```

The program uses built-in demo values so it can run without input prompts.

