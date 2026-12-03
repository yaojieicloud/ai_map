# ExportToolTExecuteCore Method (T)

| ExportToolTExecuteCore Method (T) | Spotfire 15.1 API Reference |
| --- | --- |
Implement this method to perform tool-specific logic.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExportToolT Class](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)