# CustomToolTContextGetMenuTextCore Method

| CustomToolTContextGetMenuTextCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the menu text for the tool.

            Override this method and return a string based onCurrentUICulturein order for the web player

            user interface to adapt to the localization settings of the web client user.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomToolTContext Class](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)