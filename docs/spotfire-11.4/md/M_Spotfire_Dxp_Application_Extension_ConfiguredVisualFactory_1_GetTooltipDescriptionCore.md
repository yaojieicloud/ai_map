# ConfiguredVisualFactoryTGetTooltipDescriptionCore Method

| ConfiguredVisualFactoryTGetTooltipDescriptionCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a descriptive string to display in the the tooltip for this factory. The tooltip is

            made up of a description, that can be customized with this method, and a title that

            can be supplied via[GetTooltipTitleCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipTitleCore.md).
Override this method and return a non empty string to provide a description. E.g "A donut chart is a pie chart with a hole in it.".
Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override string GetTooltipDescriptionCore()
```

##### Return Value
Type:StringA string to be used as description in tooltips.
## Version Information

---

##### 
Supported in: 11.4, 11.3
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)