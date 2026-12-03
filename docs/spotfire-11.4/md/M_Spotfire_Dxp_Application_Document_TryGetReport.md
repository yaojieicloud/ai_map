# DocumentTryGetReport Method

| DocumentTryGetReport Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the[Report](T_Spotfire_Dxp_Application_Export_Report.md)specified by name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)