# ExportToolTExecuteCore Method (T)

| ExportToolTExecuteCore Method (T) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Implement this method to perform tool-specific logic.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected override sealed void ExecuteCore( T context )
```

##### Parameters
contextType:[T](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)The tool context.
## Remarks

---
Note that this method is only called ifcontextis notnull,SupportsPromptingreturnsfalseand[IsEnabled(TContext)](M_Spotfire_Dxp_Application_Tool_1_IsEnabled.md)returnstrue.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExportToolT Class](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)