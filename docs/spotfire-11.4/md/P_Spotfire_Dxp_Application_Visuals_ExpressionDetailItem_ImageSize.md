# ExpressionDetailItemImageSize Property

| ExpressionDetailItemImageSize Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the image size of this detail item. The size is only used when the value renderer produces images. 

            Allowed values are 1-1600 pixels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExpressionDetailItem Class](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)