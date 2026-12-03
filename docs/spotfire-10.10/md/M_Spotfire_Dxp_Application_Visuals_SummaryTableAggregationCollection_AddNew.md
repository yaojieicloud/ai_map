# SummaryTableAggregationCollectionAddNew Method

| SummaryTableAggregationCollectionAddNew Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Add a aggregation method to the aggregations shown

            in the[SummaryTable](T_Spotfire_Dxp_Application_Visuals_SummaryTable.md)that owns this collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SummaryTableAggregationCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)