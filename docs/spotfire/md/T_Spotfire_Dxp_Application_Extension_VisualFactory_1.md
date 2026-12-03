# VisualFactoryT Class

| VisualFactoryT Class | Spotfire 15.1 API Reference |
| --- | --- |
Template base class for Visual Factory implementations.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)Spotfire.Dxp.Application.ExtensionVisualFactoryT[Spotfire.Dxp.Application.ExtensionConfiguredVisualFactoryT](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.ExtensionCustomVisualFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class VisualFactory<T> : VisualFactory where T : VisualContent
```

##### Type Parameters
TThe visual type.
The VisualFactoryT type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigureCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_AutoConfigureCore.md) | Override this method to configure data-dependent properties. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetContextSpecificDisplayNameCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetContextSpecificDisplayNameCore.md) | Gets the display name to use when this factory appears as a switch-to target from sourceVisual. Override and return a non-empty string to provide a context-specific name.(Inherited from[VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md).) |
|   | [GetDisplayNameCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetDisplayNameCore.md) | Gets a string to be displayed in the user interface at the access points for creating visuals via this factory. By default, the application will use the DisplayName property of the CustomTypeIdentifier associated with this class. Override this method and return a non empty string to show something else.(Inherited from[VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTooltipDescriptionCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipDescriptionCore.md) | Gets a descriptive string to display in the the tooltip for this factory. The tooltip is made up of a description, that can be customized with this method, and a title that can be supplied via GetTooltipTitleCore. Override this method and return a non empty string to provide a description. E.g "A donut chart is a pie chart with a hole in it.".(Inherited from[VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md).) |
|   | [GetTooltipTitleCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipTitleCore.md) | Gets a string to display in the title of the tooltip for this factory. The tooltip is made up of a title, that can be customized via this method, and a description that can be supplied via GetTooltipDescriptionCore. Override this method and return a non empty string to override the default behavior. E.g "Add a donut chart".(Inherited from[VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InitializeCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_InitializeCore.md) | Override this method to initialize the visual. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)