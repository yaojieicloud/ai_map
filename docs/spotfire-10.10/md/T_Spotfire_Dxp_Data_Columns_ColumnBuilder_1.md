# ColumnBuilderT Class

| ColumnBuilderT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is used to dynamically create a column. This class cannot be instantiated

            directly. It is given as an argument to the calculation method for classes inheriting from theSpotfire.Dxp.Application.Extension.CustomColumnMethod<T>class. Classes inheriting from theSpotfire.Dxp.Application.Extension.CustomCalculation<TSettings, TResults>class can also retrieve instances of this

            class by using theSpotfire.Dxp.Application.Extension.CustomCalculation<TSettings, TResults>.GetColumnBuilder<TDataValue>method.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ColumnsColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)Spotfire.Dxp.Data.ColumnsColumnBuilderTNamespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class ColumnBuilder<T> : ColumnBuilder
```

##### Type Parameters
TThe type for the values in the created column. Only the representation types of the types defined

            in[DataType](T_Spotfire_Dxp_Data_DataType.md)are allowed.
The ColumnBuilderT type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddInvalidItem](M_Spotfire_Dxp_Data_Columns_ColumnBuilder_1_AddInvalidItem.md) | Adds an invalid row to the column. The invalid row will be added as a new row after all previously added rows. |
|   | [AddInvalidItem(String)](M_Spotfire_Dxp_Data_Columns_ColumnBuilder_1_AddInvalidItem_1.md) | Obsolete.Adds an invalid row to the column. The invalid row will be added as a new row after all previously added rows. |
|   | [AddItem](M_Spotfire_Dxp_Data_Columns_ColumnBuilder_1_AddItem.md) | Adds a new row value to the column. The row will be added as a new row after all previously added rows. |
|   | [AddItems](M_Spotfire_Dxp_Data_Columns_ColumnBuilder_1_AddItems.md) | Adds all elements of a PageableListT. If the ColumnBuilderT is empty before this call, the addition can be a lot faster since in many cases the representation type in the PageableListT can be directly used without doing an element by element copy. |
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
[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)