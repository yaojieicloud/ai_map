# ToolGetToolbarIdCore Method

| ToolGetToolbarIdCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the identifier used by the custom toolbar. This is the string that you add to the ToolbarShortcuts preference

            if you want your tool to be visible in the toolbar. The default value is the name of the type.

            Override this method if you want to provide your own identifier string.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8
## See Also

---

##### Reference
[Tool Class](T_Spotfire_Dxp_Application_Tool.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)