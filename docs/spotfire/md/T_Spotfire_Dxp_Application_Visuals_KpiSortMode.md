# KpiSortMode Enumeration

| KpiSortMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents sort modes for the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(27, 0)] public enum KpiSortMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | The KPI tiles are shown in the order defined by the items in[KpiCollection](T_Spotfire_Dxp_Application_Visuals_KpiCollection.md)and the sort order of the expressions on their tile axes. |
|   | Alphabetical | 1 | The KPI tiles are shown in alphabetical order based firstly on the expressions on their tile axes and secondly on the expressions on their Y axes. |
|   | ReverseAlphabetical | 2 | The KPI tiles are shown in reversed alphabetical order based firstly on the expressions on their tile axes and secondly on the expressions on their Y axes. |
|   | HighestFirst | 3 | The KPI tiles are sorted with respect to the value on theirSortColumnwith the tile with highest value coming first. A[KpiVisualization](T_Spotfire_Dxp_Application_Visuals_KpiVisualization.md)with nothing set on theSortColumnwill be displayed inNoneorder after the ones that have theSortColumnset. |
|   | LowestFirst | 4 | The KPI tiles are sorted with respect to the value on theirSortColumnwith the tile with the lowest value coming first. A[KpiVisualization](T_Spotfire_Dxp_Application_Visuals_KpiVisualization.md)with nothing set on theSortColumnwill be displayed inNoneorder after the ones that have theSortColumnset. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)