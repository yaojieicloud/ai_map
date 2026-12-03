# SafeMonitorLock Method

| SafeMonitorLock Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a lock that will work on the UI-thread as well as on background threads.

            It must be called within a using-statement to assure that the Monitor is exited.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use lock instead.")] public static IDisposable Lock( Object lockObject )
```

##### Parameters
lockObjectType:SystemObjectThe object that shall be used to lock on
##### Return Value
Type:IDisposableA disposable object which releases the lock when disposed.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[SafeMonitor Class](T_Spotfire_Dxp_Framework_Threading_SafeMonitor.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)