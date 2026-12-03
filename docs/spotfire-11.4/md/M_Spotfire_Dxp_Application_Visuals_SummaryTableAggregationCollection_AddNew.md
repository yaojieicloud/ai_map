# SummaryTableAggregationCollectionAddNew Method

| SummaryTableAggregationCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a aggregation method to the aggregations shown

            in the[SummaryTable](T_Spotfire_Dxp_Application_Visuals_SummaryTable.md)that owns this collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SummaryTableAggregationCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableAggregationCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)