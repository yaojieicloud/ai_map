# ExpressionDetailItemImageSize Property

| ExpressionDetailItemImageSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the image size of this detail item. The size is only used when the value renderer produces images. 

            Allowed values are 1-1600 pixels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExpressionDetailItem Class](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)