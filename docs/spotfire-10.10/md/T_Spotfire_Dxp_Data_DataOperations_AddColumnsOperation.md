# AddColumnsOperation Class

| AddColumnsOperation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This operation represents an Add Columns operation performed to construct a[DataTable](T_Spotfire_Dxp_Data_DataTable.md),

            typically created by[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)Spotfire.Dxp.Data.DataOperationsAddColumnsOperationNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class AddColumnsOperation : DataOperation
```

The AddColumnsOperation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumnsSettings](P_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation_AddColumnsSettings.md) | Gets or sets the AddColumnsSettings used to add columns. |
|   | [AddedData](P_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation_AddedData.md) | Gets the DataOperation producing the added data. |
|   | [DataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md) | Gets or sets the DataLoadingBehavior for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [OriginalData](P_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation_OriginalData.md) | Gets the DataOperation producing the original data, i.e. the data before adding columns. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [CanSetAddColumnsSettings](M_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation_CanSetAddColumnsSettings.md) | Checks whether changing the AddColumnsSettings is possible. |
|   | [CanSetDataLoadingBehavior](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanSetDataLoadingBehavior.md) | Checks whether the specified DataLoadingBehavior can be set on this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)