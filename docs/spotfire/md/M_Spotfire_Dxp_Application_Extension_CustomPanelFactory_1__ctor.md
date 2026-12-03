# CustomPanelFactoryT Constructor (CustomTypeIdentifier, ExtensionIcon, DockingPlacement, PanelState, LicensedFunction)

| CustomPanelFactoryT Constructor (CustomTypeIdentifier, ExtensionIcon, DockingPlacement, PanelState, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[CustomPanelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected CustomPanelFactory( CustomTypeIdentifier typeId, ExtensionIcon icon, DockingPlacement preferredDockingPlacement, PanelState preferredPanelState, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)Type identifier.iconType:[Spotfire.Dxp.Application.ExtensionExtensionIcon](T_Spotfire_Dxp_Application_Extension_ExtensionIcon.md)Icon to use in menus and toolbars. If this parameter isnull, the panel will show up in menus, but not in toolbars.preferredDockingPlacementType:[Spotfire.Dxp.Application.LayoutDockingPlacement](T_Spotfire_Dxp_Application_Layout_DockingPlacement.md)The preferred placement.preferredPanelStateType:[Spotfire.Dxp.Application.LayoutPanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md)The preferred[PanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md).requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benullwhich means no license is required.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[CustomPanelFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)CustomPanelFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)