# CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction)

| CustomPanelFactoryT Constructor (CustomTypeIdentifier, Image, DockingPlacement, PanelState, LicensedFunction) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[CustomPanelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected CustomPanelFactory( CustomTypeIdentifier typeId, Image image, DockingPlacement preferredDockingPlacement, PanelState preferredPanelState, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)Type identifier.imageType:System.DrawingImageImage to use in menus and toolbars. If this parameter isnull, the panel will show up in menus, but not in toolbars.preferredDockingPlacementType:[Spotfire.Dxp.Application.LayoutDockingPlacement](T_Spotfire_Dxp_Application_Layout_DockingPlacement.md)The preferred placement.preferredPanelStateType:[Spotfire.Dxp.Application.LayoutPanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md)The preferred[PanelState](T_Spotfire_Dxp_Application_Layout_PanelState.md).requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomPanelFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md)CustomPanelFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)