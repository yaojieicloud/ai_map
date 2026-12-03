# CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, PanelPlacement, LicensedFunction)

| CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, PanelPlacement, LicensedFunction) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[CustomPanelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use ctor with DockingPlacement and PanelState parameters instead.")] protected CustomPanelFactory( CustomTypeIdentifier typeId, Image image, PanelPlacement preferredPlacement, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)Type identifier.imageType:System.DrawingImageImage to use in menus and toolbars. If this parameter isnull, the panel will show up in menus, but not in toolbars.preferredPlacementType:[Spotfire.Dxp.Application.LayoutPanelPlacement](T_Spotfire_Dxp_Application_Layout_PanelPlacement.md)The preferred placement.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[CustomPanelFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)CustomPanelFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)