# Verification and Validation

Verification criteria define how compliance will be demonstrated. Test cases
provide executable evidence and link directly to the artifacts they verify.

```{verification} Authorization latency criterion
:id: VER_ACCESS_001
:status: approved
:aspice_process: SYS.4
:owner: System Verification
:verification_method: Test
:verifies: SYS_ACCESS_001

Measure elapsed time from credential presentation to publication of the
authorization result. The maximum observed time shall not exceed 500 ms.
```

```{test_case} Nominal valid credential authorization
:id: TEST_ACCESS_001
:status: ready
:aspice_process: SYS.5
:owner: System Test
:verifies: SYS_ACCESS_001, VER_ACCESS_001

Present a valid credential under nominal operating conditions and confirm a
valid result is published within 500 ms.
```
