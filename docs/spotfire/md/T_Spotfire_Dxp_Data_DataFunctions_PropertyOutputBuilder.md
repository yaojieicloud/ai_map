# PropertyOutputBuilder Class

| PropertyOutputBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a builder class for outputmappings that create a new table. Used as input in[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md)Spotfire.Dxp.Data.DataFunctionsPropertyOutputBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class PropertyOutputBuilder : DataFunctionOutputBuilder
```

The PropertyOutputBuilder type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [InputToAdaptSelectionsFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_InputToAdaptSelectionsFrom.md) | Gets or sets an input where this output can find selections to remap the output data with.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
|   | [PropertyName](P_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_PropertyName.md) | Gets the name of property to set. If there is no property with that name it will become auto created when the data function is run. |
|   | [Transformations](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder_Transformations.md) | Gets the transformations that should be applied to the result.(Inherited from[DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateDataColumnPropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_CreateDataColumnPropertyOutput.md) | Create a PropertyOutputBuilder where a data column property is used as output. |
|   | [CreateDataTablePropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_CreateDataTablePropertyOutput.md) | Create a PropertyOutputBuilder where a datatable property is used as output. |
|   | [CreateDocumentPropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_CreateDocumentPropertyOutput.md) | Create a PropertyOutputBuilder where a document property is used as output. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetDataColumnProperty](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_SetDataColumnProperty.md) | Create a mapping to a column property. |
|   | [SetDataTableProperty](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_SetDataTableProperty.md) | Create a mapping to a table property. |
|   | [SetDocumentProperty](M_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder_SetDocumentProperty.md) | Create a mapping to a document property. |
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