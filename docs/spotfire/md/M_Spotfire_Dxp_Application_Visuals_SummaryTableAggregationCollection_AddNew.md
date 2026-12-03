# SummaryTableAggregationCollectionAddNew Method

| SummaryTableAggregationCollectionAddNew Method | Spotfire 15.1 API Reference |
| --- | --- |
Add a aggregation method to the aggregations shown

            in the[SummaryTable](T_Spotfire_Dxp_Application_Visuals_SummaryTable.md)that owns this collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SummaryTableAggregationColumn AddNew( string methodName )
```

##### Parameters
methodNameType:SystemStringThe method name to add.
##### Return Value
Type:[SummaryTableAggregationColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationColumn.md)The newly created[SummaryTableAggregationColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationColumn.md)resulting from the addition.
## Examples

---
This example snippet shows how to add an aggregation (Sum) to an aggregation collection.C#
```csharp
Plot.Aggregations.AddNew("Sum");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SummaryTableAggregationCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)