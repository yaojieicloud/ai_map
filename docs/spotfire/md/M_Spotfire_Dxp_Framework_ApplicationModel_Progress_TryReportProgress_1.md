# ProgressTryReportProgress Method (Int64)

| ProgressTryReportProgress Method (Int64) | Spotfire 15.1 API Reference |
| --- | --- |
Report one or more steps of progress to the currently

            executing subtask.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)TryReportProgress Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)