# CalculatedColumn Class

| CalculatedColumn Class | Spotfire 15.1 API Reference |
| --- | --- |
An instance of this class can be retrieved from a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)using the[AsT](M_Spotfire_Dxp_Data_DataColumn_As__1.md)method when the column type

            of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)is Calculated. This class is used for

            modifying the calculated column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataCalculatedColumnNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class CalculatedColumn
```

The CalculatedColumn type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Expression](P_Spotfire_Dxp_Data_CalculatedColumn_Expression.md) | Gets or sets the expression of this calculated column. See the ColumnExpression class for utility methods. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Freeze](M_Spotfire_Dxp_Data_CalculatedColumn_Freeze.md) | Freezes this CalculatedColumn column. After this operation is performed it is not possible anymore to use this class instance. |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)