# A-SPICE Requirements

This documentation organizes requirements and lifecycle artifacts according to
the Automotive SPICE process taxonomy. Every downstream artifact links to its
source to provide bidirectional traceability.

```{toctree}
:maxdepth: 2
:caption: Requirements hierarchy

01_sys1_stakeholder/index
02_sys2_system/index
03_swe1_software/index
04_hwe1_hardware/index
05_architecture/index
06_verification/index
traceability
```

## Lifecycle hierarchy

```{needflow} A-SPICE lifecycle
:filter: type in ['stakeholder_req', 'system_req', 'software_req', 'hardware_req', 'system_arch', 'software_arch', 'hardware_arch', 'verification', 'test_case']
:link_types: derives, satisfies, implements, verifies
:show_link_names:
```
