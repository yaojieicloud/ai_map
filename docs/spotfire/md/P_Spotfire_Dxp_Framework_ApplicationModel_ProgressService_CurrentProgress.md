# ProgressServiceCurrentProgress Property

| ProgressServiceCurrentProgress Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the progress object associated to the executing thread to which progress

            can be reported. The progress object is typically created 

            through a call to[ExecuteWithProgress(String, String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md).

            If no such call has been made a default progress object is returned. Any progress that is

            reported to the default progress is ignoredNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Progress CurrentProgress { get; }
```

##### Property Value
Type:[Progress](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)
## Remarks

---
This property guarantees never to return null.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ProgressService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)