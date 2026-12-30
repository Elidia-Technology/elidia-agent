---
name: payroll-management
description: "Run and reconcile payroll — gross-to-net, statutory deductions, contributions, pay cycles, reports and year-end."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [finance, payroll, compensation, statutory, reconciliation]
    related_skills: [financial-accounting, tax-research, management-accounting]
    category: finance
    requires_toolsets: [terminal]
---

# Payroll Management

Payroll turns employee data and pay rules into accurate, on-time pay and statutory filings. The work is to validate inputs, compute gross-to-net consistently, reconcile the payroll run to the ledger, and keep employee data protected.

The terminal toolset runs the user's payroll scripts, exports or CLI. The payroll system, pay calendar, statutory tables and employee master must be supplied by the user; the agent cannot verify that a payroll platform or current tax tables are configured — confirm with the user before giving system-specific steps. This skill is not tax or employment-law advice; statutory rates and filing rules are confirmed against the named jurisdiction's current primary sources.

## When to Use
- Processing a pay run: earnings, deductions, bonuses, overtime and leave.
- Reconciling gross pay, net pay, statutory deductions and employer contributions.
- Checking payroll outputs against the general ledger and bank payments.
- Preparing payroll reports, cost summaries and year-end statements.
- Reviewing payroll controls and segregation of duties.

Not for: researching statutory tax rules (use `tax-research`), recording the journal (use `financial-accounting`), or headcount planning (use `management-accounting`).

## Procedure
1. Confirm the jurisdiction, pay period, pay calendar and which pay components are in scope.
2. Validate inputs: new joiners, leavers, changes, leave, overtime and bank details — against source documents.
3. Apply current statutory rates, thresholds and contribution ceilings for the named jurisdiction and period.
4. Compute gross-to-net for each employee: earnings, pre-tax deductions, taxes, statutory contributions and net pay.
5. Reconcile totals: gross-to-net control, employer contributions, and the payroll journal to the ledger and bank file.
6. Produce payslips, statutory reports and a payroll cost summary by department or cost centre.
7. Check controls: maker-checker on inputs and outputs, restricted access to employee data and bank changes verified.
8. Archive the run's inputs, calculations, approvals and filing acknowledgements.

## Pitfalls
- Using outdated statutory rates, thresholds or contribution ceilings.
- Changing bank details without independent verification.
- Paying an employee who has left or missing a pro-rated joiner or leaver.
- Not reconciling the payroll journal to the ledger or the bank payment file.
- Sending employee data to unapproved destinations or including it in logs.

## Verification
- Statutory rates and tables match the named jurisdiction and pay period.
- Inputs are validated against source documents and approvals.
- Gross-to-net and employer contributions reconcile.
- Payroll journal ties to the ledger and the bank file.
- Employee data is protected and bank changes were independently verified.
