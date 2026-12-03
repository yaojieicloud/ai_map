# ConfiguredVisualFactoryT Class

| ConfiguredVisualFactoryT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Factory base class for creating configured visuals. A configured visual 

            gives a new unique[CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)to an existing visual. 

            Override this class to provide new AutoConfigure logic for the visual.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)TSpotfire.Dxp.Application.ExtensionConfiguredVisualFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public class ConfiguredVisualFactory<T> : VisualFactory<T> where T : VisualContent
```

##### Type Parameters
T
The ConfiguredVisualFactoryT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConfiguredVisualFactoryT](M_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1__ctor.md) | Initializes a new instance of the [T:CustomPlotFactory<T>] class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigureCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_AutoConfigureCore.md) | Override this method to configure data-dependent properties.(Inherited from[VisualFactoryT](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetDisplayNameCore](M_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1_GetDisplayNameCore.md) | Gets a string to be displayed in the user interface at the access points for creating visuals via this factory. By default, the application will use the DisplayName property of the CustomTypeIdentifier associated with this class. Override this method and return a non empty string to show something else.(Overrides[VisualFactoryGetDisplayNameCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetDisplayNameCore.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetTooltipDescriptionCore](M_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1_GetTooltipDescriptionCore.md) | Gets a descriptive string to display in the the tooltip for this factory. The tooltip is made up of a description, that can be customized with this method, and a title that can be supplied via GetTooltipTitleCore. Override this method and return a non empty string to provide a description. E.g "A donut chart is a pie chart with a hole in it.".(Overrides[VisualFactoryGetTooltipDescriptionCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipDescriptionCore.md).) |
|   | [GetTooltipTitleCore](M_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1_GetTooltipTitleCore.md) | Gets a string to display in the title of the tooltip for this factory. The tooltip is made up of a title, that can be customized via this method, and a description that can be supplied via GetTooltipDescriptionCore. Override this method and return a non empty string to override the default behavior. E.g "Add a donut chart".(Overrides[VisualFactoryGetTooltipTitleCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_GetTooltipTitleCore.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InitializeCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_InitializeCore.md) | Override this method to initialize the visual.(Inherited from[VisualFactoryT](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
Top
## Remarks

---
Objects of this type are used by the application to create new Visuals.

            Visual factories are registered with the application

            by overriding the[RegisterVisuals(AddInVisualRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterVisuals.md)method.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)