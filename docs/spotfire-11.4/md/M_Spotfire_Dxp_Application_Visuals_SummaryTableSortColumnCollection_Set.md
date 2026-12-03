# SummaryTableSortColumnCollectionSet Method

| SummaryTableSortColumnCollectionSet Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Clears any previous sort columns and adds the new sort column specified by the parameters.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SummaryTableSortColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableSortColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)