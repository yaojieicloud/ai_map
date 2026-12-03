# ColumnsOutputBuilder Class

| ColumnsOutputBuilder Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents a builder class for creating a[ColumnsOutput](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md)for a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).

            Used as input in[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md)Spotfire.Dxp.Data.DataFunctionsColumnsOutputBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | [AddNewColumnsWhenUpdating](P_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder_AddNewColumnsWhenUpdating.md) | Gets or sets a value indicating whether the columns produced the first time should be replaced when executing a second time. If false the old columns will become embedded and the new rows added. |
|   | [DataTable](P_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder_DataTable.md) | Gets or sets the table to add columns to. |
|   | [InputToAdaptSelectionsFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_InputToAdaptSelectionsFrom.md) | Gets or sets an input where this output can find selections to remap the output data with.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)