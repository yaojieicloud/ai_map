# DataOperation Class

| DataOperation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class represents an operation performed to construct a[DataTable](T_Spotfire_Dxp_Data_DataTable.md).

            An operation can have zero or more inputs. Operations with

            no inputs are typically sources, those with one input perform some

            form of transformation of the data, and those with more than one input

            join or add data. The tree structure can be

            traversed by using the[Inputs](P_Spotfire_Dxp_Data_DataOperations_DataOperation_Inputs.md)property.
TryGetOutputSignatures(IReadOnlyListDataColumnSignature) can be used to check the output of the operation.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataOperationsDataOperationMore...Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataOperation
```

The DataOperation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md) | Gets or sets the DataLoadingBehavior for this operation. |
|   | [DisplayName](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DisplayName.md) | Gets a localized display name for the operation. This string is for display purposes only. |
|   | [Inputs](P_Spotfire_Dxp_Data_DataOperations_DataOperation_Inputs.md) | Gets the inputs, if any, to the operation. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded. |
|   | [CanSetDataLoadingBehavior](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanSetDataLoadingBehavior.md) | Checks whether the specified DataLoadingBehavior can be set on this operation. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataOperationsDataOperation[Spotfire.Dxp.Data.DataOperationsAddColumnsOperation](T_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation.md)[Spotfire.Dxp.Data.DataOperationsAddRowsOperation](T_Spotfire_Dxp_Data_DataOperations_AddRowsOperation.md)[Spotfire.Dxp.Data.DataOperationsCalculationOperation](T_Spotfire_Dxp_Data_DataOperations_CalculationOperation.md)[Spotfire.Dxp.Data.DataOperationsDataConnectionOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation.md)[Spotfire.Dxp.Data.DataOperationsDataFunctionOperation](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperationsDataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md)[Spotfire.Dxp.Data.DataOperationsDataTableDataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)[Spotfire.Dxp.Data.DataOperationsDataTransformationsOperation](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md)[Spotfire.Dxp.Data.DataOperationsFreezeColumnOperation](T_Spotfire_Dxp_Data_DataOperations_FreezeColumnOperation.md)[Spotfire.Dxp.Data.DataOperationsInformationLinkOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation.md)[Spotfire.Dxp.Data.DataOperationsRemoveColumnsOperation](T_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation.md)[Spotfire.Dxp.Data.DataOperationsRemoveRowsOperation](T_Spotfire_Dxp_Data_DataOperations_RemoveRowsOperation.md)