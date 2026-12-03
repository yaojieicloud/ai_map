# CustomVisualFactoryT Class

| CustomVisualFactoryT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Factory base class for creating custom visuals. A custom visual inherits

            from[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md).

            Extend this class to provide AutoConfigure logic to your visual.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)TSpotfire.Dxp.Application.ExtensionCustomVisualFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class CustomVisualFactory<T> : VisualFactory<T> where T : CustomVisual
```

##### Type Parameters
T
The CustomVisualFactoryT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomVisualFactoryT(CustomTypeIdentifier, VisualCategory, Image)](M_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1__ctor.md) | Initializes a new instance of the CustomVisualFactoryT class. |
|   | [CustomVisualFactoryT(CustomTypeIdentifier, VisualCategory, Image, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1__ctor_1.md) | Initializes a new instance of the CustomVisualFactoryT class. |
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