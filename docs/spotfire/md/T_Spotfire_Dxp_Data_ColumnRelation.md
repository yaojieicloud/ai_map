# ColumnRelation Class

| ColumnRelation Class | Spotfire 15.1 API Reference |
| --- | --- |
This class describes an equality relation between two columns in different tables.

            A relation like '[Tbl1].[Column1] = Upper([Tbl2].[Column1])' is defined using two expressions

            '[Tbl1].[Column1]' and 'Upper([Tbl2].[Column1])'. These expressions are evaluated in the different

            source tables, so if one of the tables are external then you can use the methods provided by that

            external data source and if the table is not external then you can use the standard Spotfire expression

            language functions. Additionally you can also provide left and right transform expressions which are evaluated

            on top of the left/right expressions supporting all standard Spotfire expression language functions.

            These expression refer to the result of the corresponding expression using the name[ValueColumnName](P_Spotfire_Dxp_Data_ColumnRelation_ValueColumnName.md).

            For example you need to perform "Upper" on Tbl2 but the external system doesn't support that method you can define

            left and right expressions like '[Tbl1].[Column1]' and '[Tbl2].[Column1]' but add additional transform expressions like

            '[Value]' and 'Upper([Value])'.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataColumnRelationNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ImmutableAttribute] public sealed class ColumnRelation
```

The ColumnRelation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnRelation(String, String)](M_Spotfire_Dxp_Data_ColumnRelation__ctor.md) | Initializes a new instance of the ColumnRelation class. |
|   | [ColumnRelation(String, String, String, String)](M_Spotfire_Dxp_Data_ColumnRelation__ctor_1.md) | Initializes a new instance of the ColumnRelation class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [LeftTableName](P_Spotfire_Dxp_Data_ColumnRelation_LeftTableName.md) | Gets the name of the left table. |
|   | [RightTableName](P_Spotfire_Dxp_Data_ColumnRelation_RightTableName.md) | Gets the name of the right table. |
|   | [ValueColumnName](P_Spotfire_Dxp_Data_ColumnRelation_ValueColumnName.md) | Gets the name of the value column used for transforming the data. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateColumnNamesRelation](M_Spotfire_Dxp_Data_ColumnRelation_CreateColumnNamesRelation.md) | Creates a relation from the column names in the specified fromTable to a column in the specified toTable. |
|   | [Equals(Object)](M_Spotfire_Dxp_Data_ColumnRelation_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(ColumnRelation)](M_Spotfire_Dxp_Data_ColumnRelation_Equals.md) | Will evaluate if the descriptors are the same. The descriptors are considered equal even if the order of the expressions (left/right) are reversed. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_ColumnRelation_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)