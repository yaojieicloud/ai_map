# HeatMapSortBy Property

| HeatMapSortBy Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the measure to sort by.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CategoryKey SortBy { get; set; }
```

##### Property Value
Type:[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The measure to sort by.
## Remarks

---
Setting the property to an emptyCategoryKeyremoves the sorting. 

            A value that does not correspond to a valid measure name is 

            ignored and no sorting will take place.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HeatMap Class](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)