# DataSourceOperationReplaceDataFlow Method

| DataSourceOperationReplaceDataFlow Method | Spotfire 15.1 API Reference |
| --- | --- |
Replaces the current data flow with the supplied[DataFlow](T_Spotfire_Dxp_Data_DataFlow.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ReplaceDataFlow( DataFlow dataFlow )
```

##### Parameters
dataFlowType:[Spotfire.Dxp.DataDataFlow](T_Spotfire_Dxp_Data_DataFlow.md)The new data flow.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if replacing the data flow is not possible. |

## Remarks

---
Before calling this method, validate that[CanReplaceDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_CanReplaceDataFlow.md)returnstrue.
Note that replacing the data flow resets the data loading behavior. The reason is that not all DataLoadingBehavior settings are applicable to all types of data flows.

The data operation will be refreshed synchronously.

If only transformations are to be replaced, use ReplaceTransformations(IEnumerableDataTransformation) instead, since that method doesn't reset the data loading behavior.

It is not possible to replace with a data flow where the supplied DataSource is a DataTableDataSource.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataSourceOperationGetDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_GetDataFlow.md)