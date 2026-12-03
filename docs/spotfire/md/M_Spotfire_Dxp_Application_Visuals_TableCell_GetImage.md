# TableCellGetImage Method

| TableCellGetImage Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the image displayed in the cell. This method returns a copy of the image. The caller is responsible for disposing the image when done with it.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use TryGetImageData instead.")] public Image GetImage()
```

##### Return Value
Type:ImageAn image, or null if the cell does not contain an image.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[TableCell Class](T_Spotfire_Dxp_Application_Visuals_TableCell.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)