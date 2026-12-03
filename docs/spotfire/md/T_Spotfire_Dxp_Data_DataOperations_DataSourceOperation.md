# DataSourceOperation Class

| DataSourceOperation Class | Spotfire 15.1 API Reference |
| --- | --- |
This source operation represents data loaded from a[DataSource](T_Spotfire_Dxp_Data_DataSource.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)Spotfire.Dxp.Data.DataOperationsDataSourceOperationNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataSourceOperation : DataOperation
```

The DataSourceOperation type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [CanReplaceDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_CanReplaceDataFlow.md) | Checks whether it is possible to replace the DataFlow by calling ReplaceDataFlow(DataFlow). |
|   | [CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_CanReplaceTransformations.md) | Checks whether it is possible to replace transformations. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_GetDataFlow.md) | Gets a copy of the DataFlow. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_GetTransformations.md) | Gets a copy of the DataTransformations contained in the data flow. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [ReplaceDataFlow](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_ReplaceDataFlow.md) | Replaces the current data flow with the supplied DataFlow. |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataSourceOperation_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations contained in the DataFlow, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
Top
## Remarks

---
See[DataTableDataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)for data loaded from a[DataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md).

            See[InformationLinkOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation.md)for On-Demand loaded data from an Information Link.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)