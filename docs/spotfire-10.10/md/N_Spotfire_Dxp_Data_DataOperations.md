# Spotfire.Dxp.Data.DataOperations Namespace

| Spotfire.Dxp.Data.DataOperations Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.DataOperationsnamespace contains classes that represent operations performed on a[DataTable].
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AddColumnsOperation](T_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation.md) | This operation represents an Add Columns operation performed to construct a DataTable, typically created by AddColumns(DataSource, AddColumnsSettings). |
|   | [AddRowsOperation](T_Spotfire_Dxp_Data_DataOperations_AddRowsOperation.md) | This operation represents an Add Rows operation performed to construct a DataTable, typically created by AddRows(DataSource, AddRowsSettings). |
|   | [CalculationOperation](T_Spotfire_Dxp_Data_DataOperations_CalculationOperation.md) | This source operation represents the output of a Calculation, for example the result of running Data Relationships. |
|   | [DataConnectionOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOnDemandOperation.md) | This source operation represents On-Demand loaded data from a view in a Data Connection. |
|   | [DataConnectionOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation.md) | This source operation represents data loaded from a view in a Data Connection. |
|   | [DataFunctionOperation](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md) | This source operation represents an output of a DataFunction. |
|   | [DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md) | This class represents an operation performed to construct a DataTable. An operation can have zero or more inputs. Operations with no inputs are typically sources, those with one input perform some form of transformation of the data, and those with more than one input join or add data. The tree structure can be traversed by using the Inputs property. TryGetOutputSignatures(IReadOnlyListDataColumnSignature) can be used to check the output of the operation. |
|   | [DataOperationSupportingTransformations](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md) | Utility wrapper for accessing DataOperations that may have DataTransformations. |
|   | [DataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md) | This source operation represents data loaded from a DataSource. |
|   | [DataTableDataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md) | This source operation represents data read from another DataTable in the analysis. |
|   | [DataTransformationsOperation](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md) | This operation represents a list of transformations (at least one) applied on the output of another DataOperation. Operations of this type are typically created with AddTransformation(DataTransformation). |
|   | [FreezeColumnOperation](T_Spotfire_Dxp_Data_DataOperations_FreezeColumnOperation.md) | Represents a Freeze column operation. |
|   | [InformationLinkOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation.md) | This source operation represents On-Demand loaded data from an Information Link. |
|   | [RemoveColumnsOperation](T_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation.md) | This operation represents removal of columns from the output of another DataOperation, for example created by Remove(String). |
|   | [RemoveRowsOperation](T_Spotfire_Dxp_Data_DataOperations_RemoveRowsOperation.md) | This operation represents removal of rows from the output of another DataOperation, for example created by RemoveRows(RowSelection). |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md) | The data loading behavior of a DataOperation in a SourceView. |
