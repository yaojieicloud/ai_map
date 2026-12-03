# RemoveColumnsOperation Class

| RemoveColumnsOperation Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This operation represents removal of columns from the output of another[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md),

            for example created by[Remove(String)](M_Spotfire_Dxp_Data_DataColumnCollection_Remove_3.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)Spotfire.Dxp.Data.DataOperationsRemoveColumnsOperationNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class RemoveColumnsOperation : DataOperation
```

The RemoveColumnsOperation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md) | Gets or sets the DataLoadingBehavior for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [OriginalData](P_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation_OriginalData.md) | Gets the DataOperation producing the original data, before columns were removed. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [CanSetDataLoadingBehavior](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanSetDataLoadingBehavior.md) | Checks whether the specified DataLoadingBehavior can be set on this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetRemovedColumns](M_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation_GetRemovedColumns.md) | Gets a copy of the DataColumnSignatures representing the columns that are removed by this operation. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)