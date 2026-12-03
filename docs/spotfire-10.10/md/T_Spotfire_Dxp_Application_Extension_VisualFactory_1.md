# VisualFactoryT Class

| VisualFactoryT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Template base class for Visual Factory implementations.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionVisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)Spotfire.Dxp.Application.ExtensionVisualFactoryT[Spotfire.Dxp.Application.ExtensionConfiguredVisualFactoryT](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.ExtensionCustomVisualFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InitializeCore](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_InitializeCore.md) | Override this method to initialize the visual. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)