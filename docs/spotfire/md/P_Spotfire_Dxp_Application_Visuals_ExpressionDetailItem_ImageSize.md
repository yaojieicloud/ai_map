# ExpressionDetailItemImageSize Property

| ExpressionDetailItemImageSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the image size of this detail item. The size is only used when the value renderer produces images. 

            Allowed values are 1-1600 pixels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float ImageSize { get; set; }
```

##### Property Value
Type:SingleThe image size of the detail item, in pixels.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when set to a value outside of the valid range 1-1600. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionDetailItem Class](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)