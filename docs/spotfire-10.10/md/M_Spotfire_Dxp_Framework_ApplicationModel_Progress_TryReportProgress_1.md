# ProgressTryReportProgress Method (Int64)

| ProgressTryReportProgress Method (Int64) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Report one or more steps of progress to the currently

            executing subtask.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract void TryReportProgress( long progressIncrement )
```

##### Parameters
progressIncrementType:SystemInt64The amount of progress to report, 

            for example the number of lines read, the number of records processed, etc.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfprogressIncrementis zero or a negative number. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)TryReportProgress Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)