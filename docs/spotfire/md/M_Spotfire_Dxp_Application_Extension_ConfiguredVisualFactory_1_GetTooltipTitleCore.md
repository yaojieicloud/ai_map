# ConfiguredVisualFactoryTGetTooltipTitleCore Method

| ConfiguredVisualFactoryTGetTooltipTitleCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a string to display in the title of the tooltip for this factory. The tooltip is made

            up of a title, that can be customized via this method, and a description that can be supplied

            via[GetTooltipDescriptionCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipDescriptionCore.md).
Override this method and return a non empty string to override the default behavior. E.g "Add a donut chart".
Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)