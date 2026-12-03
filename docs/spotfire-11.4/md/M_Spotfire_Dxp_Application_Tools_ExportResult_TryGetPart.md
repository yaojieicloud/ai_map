# ExportResultTryGetPart Method

| ExportResultTryGetPart Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the part with the specified path.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExportResult Class](T_Spotfire_Dxp_Application_Tools_ExportResult.md)[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)