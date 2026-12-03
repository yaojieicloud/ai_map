# ColumnsChangedResult Class

| ColumnsChangedResult Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This is a report on the changes in a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)after a large
            operation such as[ReplaceData(DataSource)](M_Spotfire_Dxp_Data_DataTable_ReplaceData.md)is performed. It should be used
            to notify the user of the changes.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataColumnsChangedResultNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class ColumnsChangedResult
```

The ColumnsChangedResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddedColumns](P_Spotfire_Dxp_Data_ColumnsChangedResult_AddedColumns.md) | Gets the names of the added columns. |
|   | [ColumnMismatch](P_Spotfire_Dxp_Data_ColumnsChangedResult_ColumnMismatch.md) | Gets a value indicating whether some columns match, but not all, or not. Column additions do not count as mismatches. |
|   | [InvalidatedColumns](P_Spotfire_Dxp_Data_ColumnsChangedResult_InvalidatedColumns.md) | Gets the names of the invalidated columns. |
|   | [InvalidatedHierarchies](P_Spotfire_Dxp_Data_ColumnsChangedResult_InvalidatedHierarchies.md) | Gets the names of the invalidated hierarchies. |
|   | [NameChanges](P_Spotfire_Dxp_Data_ColumnsChangedResult_NameChanges.md) | Gets the old and new names of the renamed columns. A list of string arrays with two elements, the first element is the old name and the second is the new name. |
|   | [NoMatchingColumns](P_Spotfire_Dxp_Data_ColumnsChangedResult_NoMatchingColumns.md) | Gets a value indicating whether no columns match or not. |
|   | [PrimaryKeyMismatch](P_Spotfire_Dxp_Data_ColumnsChangedResult_PrimaryKeyMismatch.md) | Gets a value indicating whether the primary key could not be matched to the new data set or not. |
|   | [RemovedColumns](P_Spotfire_Dxp_Data_ColumnsChangedResult_RemovedColumns.md) | Gets the names of the removed columns. |
|   | [TypeChanges](P_Spotfire_Dxp_Data_ColumnsChangedResult_TypeChanges.md) | Gets the name, old type name, and new type name for all columns that have changed their data type. A list of string arrays with three elements, the first element is the name, the second is the old type name and the third is the new type name. |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)