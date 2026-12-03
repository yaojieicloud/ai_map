# CustomPanelFactoryT Class

| CustomPanelFactoryT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Base class for factories that create a[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomPanelFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class CustomPanelFactory<T> where T : CustomPanel
```

##### Type Parameters
TThe CustomPanel type.
The CustomPanelFactoryT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, PanelPlacement)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_2.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, DockingPlacement, PanelState)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor.md) | Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, PanelPlacement, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_3.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_1.md) | Initializes a new instance of the CustomPanelFactoryT class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCore](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1_CreateCore.md) | Override this method to create the new Panel. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Panel factories are made available to the application

            by overriding the[RegisterPanels(AddInPanelRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterPanels.md)method.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)