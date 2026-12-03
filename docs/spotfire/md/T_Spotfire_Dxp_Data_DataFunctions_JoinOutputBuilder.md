# JoinOutputBuilder Class

| JoinOutputBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a builder class for outputmappings that add columns to a table. Used as input in[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md)Spotfire.Dxp.Data.DataFunctionsJoinOutputBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class JoinOutputBuilder : DataFunctionOutputBuilder
```

The JoinOutputBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [JoinOutputBuilder](M_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder__ctor.md) | Initializes a new instance of the JoinOutputBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTable](P_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder_DataTable.md) | Gets or sets the table to add rows to. |
|   | [IgnoredColumns](P_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder_IgnoredColumns.md) | Gets the columns not included in the mapping or the additional columns from the output that should be ignored. |
|   | [InputToAdaptSelectionsFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_InputToAdaptSelectionsFrom.md) | Gets or sets an input where this output can find selections to remap the output data with.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
|   | [JoinType](P_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder_JoinType.md) | Gets or sets the type of join that should occur. |
|   | [Map](P_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder_Map.md) | Gets a map matching columns from the original table to columns in the output. |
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