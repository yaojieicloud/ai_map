# RowsOutputBuilder Class

| RowsOutputBuilder Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a builder class for creating a[RowsOutput](T_Spotfire_Dxp_Data_DataFunctions_RowsOutput.md)for a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).

            Used as input in[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md)Spotfire.Dxp.Data.DataFunctionsRowsOutputBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class RowsOutputBuilder : DataFunctionOutputBuilder
```

The RowsOutputBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [RowsOutputBuilder](M_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder__ctor.md) | Initializes a new instance of the RowsOutputBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTable](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_DataTable.md) | Gets or sets the table to add rows to. |
|   | [IgnoredColumns](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_IgnoredColumns.md) | Gets the columns not included in the mapping or the additional columns from the output that should be ignored. |
|   | [InputToAdaptSelectionsFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_InputToAdaptSelectionsFrom.md) | Gets or sets an input where this output can find selections to remap the output data with.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
|   | [Map](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_Map.md) | Gets a map matching columns from the original table to columns in the output. |
|   | [NewRowSourceValue](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_NewRowSourceValue.md) | Gets or sets the value that new elements in the row source column should get. |
|   | [OriginalRowSourceValue](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_OriginalRowSourceValue.md) | Gets or sets the value that the existing elements in the row source column should get. |
|   | [ReplaceRowsWhenUpdating](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_ReplaceRowsWhenUpdating.md) | Gets or sets a value indicating whether the rows produced the first time should be replaced when executing a second time. If false the old rows will become embedded and the new rows added. |
|   | [RowSourceColumn](P_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder_RowSourceColumn.md) | Gets or sets the column in the table that will be created to indicate the source of the rows. |
|   | [Transformations](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_Transformations.md) | Gets the transformations that should be applied to the result.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)