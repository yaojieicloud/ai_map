# ConfiguredVisualFactoryT Class

| ConfiguredVisualFactoryT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Factory base class for creating configured visuals. A configured visual 

            gives a new unique[CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)to an existing visual. 

            Override this class to provide new AutoConfigure logic for the visual.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)TSpotfire.Dxp.Application.ExtensionConfiguredVisualFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)