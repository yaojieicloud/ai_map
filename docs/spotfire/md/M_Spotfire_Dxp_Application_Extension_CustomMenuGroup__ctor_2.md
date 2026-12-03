# CustomMenuGroup Constructor (String, Image)

| CustomMenuGroup Constructor (String, Image) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[CustomMenuGroup](T_Spotfire_Dxp_Application_Extension_CustomMenuGroup.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use ctor with ExtensionIcon instead.")] public CustomMenuGroup( string menuText, Image image )
```

##### Parameters
menuTextType:SystemStringThe text shown on the group menu.imageType:System.DrawingImageThe image used as icon in the menu
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfmenuTextisnullor an empty string, orimageis null. |

## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[CustomMenuGroup Class](T_Spotfire_Dxp_Application_Extension_CustomMenuGroup.md)CustomMenuGroup Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)