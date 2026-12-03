# CustomPanelFactoryT Class

| CustomPanelFactoryT Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for factories that create a[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomPanelFactoryTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, PanelPlacement)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_3.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, DockingPlacement, PanelState)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_1.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, PanelPlacement, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_4.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, ExtensionIcon, DockingPlacement, PanelState, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor.md) | Initializes a new instance of the CustomPanelFactoryT class. |
|   | [CustomPanelFactoryT(CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1__ctor_2.md) | Obsolete.Initializes a new instance of the CustomPanelFactoryT class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [SupportsEditingModeOnly](P_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1_SupportsEditingModeOnly.md) | Gets a value indicating whether the associated Panel should be available in editing mode only. If this property returns true and the application is in viewing mode, the panel will be hidden and the menu command to toggle its visibility will be disabled. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCore](M_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1_CreateCore.md) | Override this method to create the new Panel. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)