# DataTableDataSourceOperation Class

| DataTableDataSourceOperation Class | Spotfire 15.1 API Reference |
| --- | --- |
This source operation represents data read from another[DataTable](T_Spotfire_Dxp_Data_DataTable.md)in the analysis.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)Spotfire.Dxp.Data.DataOperationsDataTableDataSourceOperationNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataTableDataSourceOperation : DataOperation
```

The DataTableDataSourceOperation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTable](P_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_DataTable.md) | Gets the DataTable that data is read from. |
|   | [UpdateBehavior](P_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_UpdateBehavior.md) | Gets or sets the DataTableDataSourceUpdateBehavior. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_CanReplaceTransformations.md) | Checks whether it is possible to replace transformations. |
|   | [CanSetUpdateBehavior](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_CanSetUpdateBehavior.md) | Checks whether the specified DataTableDataSourceUpdateBehavior can be set as UpdateBehavior for this operation. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_GetTransformations.md) | Gets a copy of the DataTransformations performed on the data read from the DataTable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations performed on the data read from the DataTable, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
Top
## Remarks

---
See[DataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md)for data loaded from other[DataSource](T_Spotfire_Dxp_Data_DataSource.md)s.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)