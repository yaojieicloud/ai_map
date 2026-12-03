# ExportResultTryGetPart Method

| ExportResultTryGetPart Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the part with the specified path.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetPart( string relativePath, out ExportResultPart value )
```

##### Parameters
relativePathType:SystemStringThe relative path of the part to get.valueType:[Spotfire.Dxp.Application.ToolsExportResultPart](T_Spotfire_Dxp_Application_Tools_ExportResultPart.md)If the part could be find
##### Return Value
Type:BooleanTrueif the part could be found; otherwiseFalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExportResult Class](T_Spotfire_Dxp_Application_Tools_ExportResult.md)[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)