# SummaryTableSortColumnCollectionSet Method

| SummaryTableSortColumnCollectionSet Method | Spotfire 15.1 API Reference |
| --- | --- |
Clears any previous sort columns and adds the new sort column specified by the parameters.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SummaryTableSortColumn Set( SummaryTableAggregationColumn colToSortBy, SortOrder sortOrder )
```

##### Parameters
colToSortByType:[Spotfire.Dxp.Application.VisualsSummaryTableAggregationColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationColumn.md)The column to sort by.sortOrderType:[Spotfire.Dxp.DataSortOrder](T_Spotfire_Dxp_Data_SortOrder.md)The[SortOrder](T_Spotfire_Dxp_Data_SortOrder.md)to use.
##### Return Value
Type:[SummaryTableSortColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableSortColumn.md)The newly created[SummaryTableSortColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableSortColumn.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SummaryTableSortColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableSortColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)