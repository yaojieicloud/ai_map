# ReportExportToPdf Method (Stream)

| ReportExportToPdf Method (Stream) | Spotfire 15.1 API Reference |
| --- | --- |
Exports the report as PDF with the resulting bytes in the specified stream.Namespace:[Spotfire.Dxp.Application.Export](N_Spotfire_Dxp_Application_Export.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool ExportToPdf( Stream outputStream )
```

##### Parameters
outputStreamType:System.IOStreamThe output stream.
##### Return Value
Type:BooleanTrueif all pages were exported successfully; otherwiseFalse
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Report Class](T_Spotfire_Dxp_Application_Export_Report.md)ExportToPdf Overload[Spotfire.Dxp.Application.Export Namespace](N_Spotfire_Dxp_Application_Export.md)