# ColumnsOutputBuilder Class

| ColumnsOutputBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a builder class for creating a[ColumnsOutput](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md)for a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).

            Used as input in[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md)Spotfire.Dxp.Data.DataFunctionsColumnsOutputBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ColumnsOutputBuilder : DataFunctionOutputBuilder
```

The ColumnsOutputBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnsOutputBuilder](M_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder__ctor.md) | Initializes a new instance of the ColumnsOutputBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddNewColumnsWhenUpdating](P_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder_AddNewColumnsWhenUpdating.md) | Obsolete.Gets or sets a value indicating whether the new columns produced should be added even if it has run before. If false (the default) the old columns are replaced. |
|   | [DataTable](P_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder_DataTable.md) | Gets or sets the table to add columns to. |
|   | [InputToAdaptSelectionsFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_InputToAdaptSelectionsFrom.md) | Gets or sets an input where this output can find selections to remap the output data with.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
|   | [Transformations](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_Transformations.md) | Gets the transformations that should be applied to the result.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)