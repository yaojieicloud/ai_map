# TableCellCanHaveImage Property

| TableCellCanHaveImage Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether this instance can have image.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool CanHaveImage { get; }
```

##### Property Value
Type:Booleantrueif this instance can have image; otherwise,false.
## Remarks

---
This is a convenience property to avoid calling GetImage when not

            necessary.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableCell Class](T_Spotfire_Dxp_Application_Visuals_TableCell.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)