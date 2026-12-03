# BaseMap Class

| BaseMap Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Maps row indexes between a base view and a derived view. A base view is typically a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)and a derived view is a[DataView](T_Spotfire_Dxp_Data_DataView.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataBaseMapNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetBaseRowIndex](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndex.md) | Gets the first row index in base view for a certain derived row index. |
|   | [GetBaseRowIndexes(Int32)](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndexes_1.md) | Converts a derived row index to a set of base row indexes. |
|   | [GetBaseRowIndexes(IndexSet)](M_Spotfire_Dxp_Data_BaseMap_GetBaseRowIndexes.md) | Converts a set of derived row indexes to a set of base row indexes. |
|   | [GetDerivedRowIndex](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndex.md) | Gets the first row index in derived view for a certain base row index. |
|   | [GetDerivedRowIndexes(Int32)](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndexes_1.md) | Converts a base row index to a set of derived row indexes. |
|   | [GetDerivedRowIndexes(IndexSet)](M_Spotfire_Dxp_Data_BaseMap_GetDerivedRowIndexes.md) | Converts a set of base row indexes to a set of derived row indexes. |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)