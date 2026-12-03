# ExportToolTExecuteCore Method (T)

| ExportToolTExecuteCore Method (T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Implement this method to perform tool-specific logic.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExportToolT Class](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)