# IDataColumn Interface

| IDataColumn Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This is the interface for reading data from a column.

            You should not implement this interface. Use the[ColumnBuilderT](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)class to create columns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)