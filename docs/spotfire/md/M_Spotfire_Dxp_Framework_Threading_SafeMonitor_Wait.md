# SafeMonitorWait Method

| SafeMonitorWait Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Blocks until the waitDelegate returns false.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[SafeMonitor Class](T_Spotfire_Dxp_Framework_Threading_SafeMonitor.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)