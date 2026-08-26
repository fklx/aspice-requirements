# Traceability

## Requirements overview

```{needtable}
:types: stakeholder_req, system_req, software_req, hardware_req
:columns: id;title;type;status;aspice_process;owner;asil;outgoing
:style: table
```

## Architecture allocation

```{needtable}
:types: system_arch, software_arch, hardware_arch
:columns: id;title;type;aspice_process;satisfies;implements
:style: table
```

## Verification coverage

```{needtable}
:types: verification, test_case
:columns: id;title;type;status;aspice_process;verifies
:style: table
```

## Orphan requirements

The following requirements do not yet have an incoming architecture,
verification, or downstream derivation link.

```{needtable}
:filter: type in ['stakeholder_req', 'system_req', 'software_req', 'hardware_req'] and len(derives_back) == 0 and len(satisfies_back) == 0 and len(implements_back) == 0 and len(verifies_back) == 0
:columns: id;title;type;status;aspice_process;owner
:style: table
```
