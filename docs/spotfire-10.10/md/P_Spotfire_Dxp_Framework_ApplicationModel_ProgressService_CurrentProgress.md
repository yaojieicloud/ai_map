# ProgressServiceCurrentProgress Property

| ProgressServiceCurrentProgress Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the progress object associated to the executing thread to which progress

            can be reported. The progress object is typically created 

            through a call to[ExecuteWithProgress(String, String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md).

            If no such call has been made a default progress object is returned. Any progress that is

            reported to the default progress is ignoredNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ProgressService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)