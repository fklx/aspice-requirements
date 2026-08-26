# SWE.1 Software Requirements Analysis

Derive software requirements from allocated system requirements. Keep each
requirement solution-independent and measurable.

```{software_req} Credential validation service
:id: SWE_ACCESS_001
:status: approved
:aspice_process: SWE.1
:owner: Software Engineering
:asil: QM
:verification_method: Test
:derives: SYS_ACCESS_001

The credential validation service shall return `valid` or `invalid` to its
caller within 300 ms after receiving a syntactically valid request.
```
