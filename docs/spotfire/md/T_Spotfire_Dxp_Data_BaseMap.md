# BaseMap Class

| BaseMap Class | Spotfire 15.1 API Reference |
| --- | --- |
Maps row indexes between a base view and a derived view. A base view is typically a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)and a derived view is a[DataView](T_Spotfire_Dxp_Data_DataView.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataBaseMapNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class BaseMap
```

The BaseMap type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BaseRowCount](P_Spotfire_Dxp_Data_BaseMap_BaseRowCount.md) | Gets the number of rows in the base view. |
|   | [DerivedRowCount](P_Spotfire_Dxp_Data_BaseMap_DerivedRowCount.md) | Gets the number of rows in the derived view. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetBaseRowIndex](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndex.md) | Gets the first row index in base view for a certain derived row index. |
|   | [GetBaseRowIndexes(Int32)](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndexes_1.md) | Converts a derived row index to a set of base row indexes. |
|   | [GetBaseRowIndexes(IndexSet)](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndexes.md) | Converts a set of derived row indexes to a set of base row indexes. |
|   | [GetDerivedRowIndex](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndex.md) | Gets the first row index in derived view for a certain base row index. |
|   | [GetDerivedRowIndexes(Int32)](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndexes_1.md) | Converts a base row index to a set of derived row indexes. |
|   | [GetDerivedRowIndexes(IndexSet)](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndexes.md) | Converts a set of base row indexes to a set of derived row indexes. |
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