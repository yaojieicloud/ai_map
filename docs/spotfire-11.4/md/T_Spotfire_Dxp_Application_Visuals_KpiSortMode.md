# KpiSortMode Enumeration

| KpiSortMode Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents sort modes for the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)