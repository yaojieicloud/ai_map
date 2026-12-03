# TableCellCanHaveImage Property

| TableCellCanHaveImage Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether this instance can have image.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableCell Class](T_Spotfire_Dxp_Application_Visuals_TableCell.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)