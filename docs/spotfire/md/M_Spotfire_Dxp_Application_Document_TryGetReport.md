# DocumentTryGetReport Method

| DocumentTryGetReport Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the[Report](T_Spotfire_Dxp_Application_Export_Report.md)specified by name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetReport( string reportName, out Report report )
```

##### Parameters
reportNameType:SystemStringThe name of the report.reportType:[Spotfire.Dxp.Application.ExportReport](T_Spotfire_Dxp_Application_Export_Report.md)The report, or null if not found.
##### Return Value
Type:BooleanTrueif the report specified by name was found; otherwiseFalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)