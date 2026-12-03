# ConfiguredVisualFactoryTGetTooltipTitleCore Method

| ConfiguredVisualFactoryTGetTooltipTitleCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a string to display in the title of the tooltip for this factory. The tooltip is made

            up of a title, that can be customized via this method, and a description that can be supplied

            via[GetTooltipDescriptionCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipDescriptionCore.md).
Override this method and return a non empty string to override the default behavior. E.g "Add a donut chart".
Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override string GetTooltipTitleCore()
```

##### Return Value
Type:StringA string to be used as title in tooltips.
## Version Information

---

##### 
Supported in: 11.4, 11.3
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)