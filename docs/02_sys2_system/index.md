# SYS.2 System Requirements Analysis

Refine stakeholder needs into verifiable system requirements and maintain
traceability to their source.

```{system_req} Driver authorization decision
:id: SYS_ACCESS_001
:status: approved
:aspice_process: SYS.2
:owner: System Engineering
:asil: QM
:verification_method: Test
:derives: STKH_ACCESS_001

The system shall determine whether a presented driver credential is valid
within 500 ms of credential presentation.

**Acceptance criteria:** The authorization result is available within 500 ms
for every credential in the defined nominal operating range.
```

```{system_req} Authorization indication
:id: SYS_ACCESS_002
:status: draft
:aspice_process: SYS.2
:owner: System Engineering
:asil: QM
:verification_method: Test
:derives: STKH_ACCESS_001

The system shall communicate the driver authorization result to the driver and
to the vehicle control function.
```
