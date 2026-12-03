# SafeMonitorWait Method

| SafeMonitorWait Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Blocks until the waitDelegate returns false.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Monitor.Wait instead.")] public static void Wait( Object lockObject, SafeMonitorWaitUntilFalseComputer waitUntilFalseComputer )
```

##### Parameters
lockObjectType:SystemObjectThe object on which to wait.waitUntilFalseComputerType:[Spotfire.Dxp.Framework.ThreadingSafeMonitorWaitUntilFalseComputer](T_Spotfire_Dxp_Framework_Threading_SafeMonitor_WaitUntilFalseComputer.md)A delegate specifying when waiting should stop.

            Shall returnfalsewhen the condition is satisfied and the calling thread should stop waiting.
## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[SafeMonitor Class](T_Spotfire_Dxp_Framework_Threading_SafeMonitor.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)