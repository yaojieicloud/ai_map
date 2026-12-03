# AnalysisApplicationExit Method

| AnalysisApplicationExit Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Instructs this analysis application instance to exit.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract void Exit()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | This method is called in the Spotfire Web Player. |

## Remarks

---
This method is not supported in the Spotfire Web Player. Calling it there will cause aNotSupportedExceptionto be thrown.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)