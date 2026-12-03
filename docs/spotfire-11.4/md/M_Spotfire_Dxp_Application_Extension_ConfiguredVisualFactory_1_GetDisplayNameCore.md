# ConfiguredVisualFactoryTGetDisplayNameCore Method

| ConfiguredVisualFactoryTGetDisplayNameCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a string to be displayed in the user interface at the access points for creating visuals via this factory. By default, the application will

            use the DisplayName property of the[CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)associated with this class.

            Override this method and return a non empty string to show something else.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override string GetDisplayNameCore()
```

##### Return Value
Type:StringA string to shown in the user interface for this factory.
## Remarks

---
Note that the default behavior does not fully support localization, as the[CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)is static and will only have one value for the DisplayName property. To support multiple locales it is

            recommended to implement this method.
## Version Information

---

##### 
Supported in: 11.4, 11.3
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)