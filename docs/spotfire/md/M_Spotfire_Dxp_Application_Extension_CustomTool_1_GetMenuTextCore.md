# CustomToolTContextGetMenuTextCore Method

| CustomToolTContextGetMenuTextCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the menu text for the tool.

            Override this method and return a string based onCurrentUICulturein order for the web player

            user interface to adapt to the localization settings of the web client user.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual string GetMenuTextCore()
```

##### Return Value
Type:StringThe menu text to display for the tool. Use an ampersand (&) to define the access key for the tool.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomToolTContext Class](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)