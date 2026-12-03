# DocumentTryGetReport Method

| DocumentTryGetReport Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the[Report](T_Spotfire_Dxp_Application_Export_Report.md)specified by name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)