# IDataColumn Interface

| IDataColumn Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is the interface for reading data from a column.

            You should not implement this interface. Use the[ColumnBuilderT](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)class to create columns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public interface IDataColumn
```

The IDataColumn type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Hierarchy](P_Spotfire_Dxp_Data_IDataColumn_Hierarchy.md) | Gets the hierarchy of the column, this is either the hierarchy in the case of a hierarchy column or the indexed column for other columns. |
|   | [Properties](P_Spotfire_Dxp_Data_IDataColumn_Properties.md) | Gets the properties (metadata) of the column. |
|   | [RowValues](P_Spotfire_Dxp_Data_IDataColumn_RowValues.md) | Gets the row values for the column. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)