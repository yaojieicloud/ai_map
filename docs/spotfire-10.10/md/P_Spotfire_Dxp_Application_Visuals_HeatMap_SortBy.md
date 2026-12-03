# HeatMapSortBy Property

| HeatMapSortBy Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the measure to sort by.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HeatMap Class](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)