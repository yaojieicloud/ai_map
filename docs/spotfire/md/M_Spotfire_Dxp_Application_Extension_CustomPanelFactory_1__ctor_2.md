# CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction)

| CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[CustomPanelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use ctor with ExtensionIcon instead.")] protected CustomPanelFactory( CustomTypeIdentifier typeId, Image image, DockingPlacement preferredDockingPlacement, PanelState preferredPanelState, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)Type identifier.imageType:System.DrawingImageImage to use in menus and toolbars. If this parameter isnull, the panel will show up in menus, but not in toolbars.preferredDockingPlacementType:[Spotfire.Dxp.Application.LayoutDockingPlacement](T_Spotfire_Dxp_Application_Layout_DockingPlacement.md)The preferred placement.preferredPanelStateType:[Spotfire.Dxp.Application.LayoutPanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md)The preferred[PanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md).requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[CustomPanelFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)CustomPanelFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)