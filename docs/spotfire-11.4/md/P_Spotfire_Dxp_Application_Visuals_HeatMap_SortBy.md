# HeatMapSortBy Property

| HeatMapSortBy Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the measure to sort by.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[HeatMap Class](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)