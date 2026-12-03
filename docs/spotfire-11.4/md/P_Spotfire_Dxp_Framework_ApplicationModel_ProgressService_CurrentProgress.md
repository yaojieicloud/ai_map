# ProgressServiceCurrentProgress Property

| ProgressServiceCurrentProgress Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the progress object associated to the executing thread to which progress

            can be reported. The progress object is typically created 

            through a call to[ExecuteWithProgress(String, String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md).

            If no such call has been made a default progress object is returned. Any progress that is

            reported to the default progress is ignoredNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ProgressService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)