# ExtensionIconFromStream Method

| ExtensionIconFromStream Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates an icon from a stream of image data. The data must be in PNG format.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ExtensionIcon FromStream( Stream stream )
```

##### Parameters
streamType:System.IOStreamStream containing image data.
##### Return Value
Type:[ExtensionIcon](T_Spotfire_Dxp_Application_Extension_ExtensionIcon.md)An icon.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if stream is null. |
| ArgumentException | Thrown if the data is in an unsupported format. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[ExtensionIcon Class](T_Spotfire_Dxp_Application_Extension_ExtensionIcon.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)