# DataSourceOperationReplaceDataFlow Method

| DataSourceOperationReplaceDataFlow Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Replaces the current data flow with the supplied[DataFlow](T_Spotfire_Dxp_Data_DataFlow.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataSourceOperationGetDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_GetDataFlow.md)