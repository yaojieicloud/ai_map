# ToolGetToolbarIdCore Method

| ToolGetToolbarIdCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the identifier used by the custom toolbar. This is the string that you add to the ToolbarShortcuts preference

            if you want your tool to be visible in the toolbar. The default value is the name of the type.

            Override this method if you want to provide your own identifier string.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual string GetToolbarIdCore()
```

##### Return Value
Type:StringThe id used in the toolbar.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Tool Class](T_Spotfire_Dxp_Application_Tool.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)