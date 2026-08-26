# Architecture and Allocation

Architecture artifacts document allocation and satisfy analyzed requirements.

## SYS.3 System Architectural Design

```{system_arch} Driver access subsystem
:id: SYSARCH_ACCESS_001
:status: approved
:aspice_process: SYS.3
:owner: System Architecture
:satisfies: SYS_ACCESS_001, SYS_ACCESS_002

The driver access subsystem consists of a credential reader, credential
validation service, and authorization result interface.
```

## SWE.2 Software Architectural Design

```{software_arch} Credential validation component
:id: SWEARCH_ACCESS_001
:status: approved
:aspice_process: SWE.2
:owner: Software Architecture
:implements: SWE_ACCESS_001

A stateless validation component exposes the credential validation service and
obtains trust data through a versioned repository interface.
```

## HWE.2 Hardware Design

```{hardware_arch} Credential reader component
:id: HWEARCH_ACCESS_001
:status: approved
:aspice_process: HWE.2
:owner: Hardware Architecture
:implements: HWE_ACCESS_001

The credential reader component provides detection, payload acquisition, and a
monitored communication interface to the processing unit.
```
