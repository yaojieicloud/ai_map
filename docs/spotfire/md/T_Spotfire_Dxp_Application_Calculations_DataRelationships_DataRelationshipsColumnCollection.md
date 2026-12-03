# DataRelationshipsColumnCollection Class

| DataRelationshipsColumnCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a collection of[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)s selected as input for a[DataRelationshipsCalculation](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculation.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Calculations.DataRelationshipsDataRelationshipsColumnCollectionNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataRelationshipsColumnCollection : ICollection<DataColumn>, IEnumerable<DataColumn>, IEnumerable
```

The DataRelationshipsColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_Count.md) | The number of DataColumns in the collection. |
|   | [IsReadOnly](P_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_IsReadOnly.md) | Determines if the collection is readonly. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_Add.md) | Add a DataColumn to this collection |
|   | [AddRange](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_AddRange.md) | Adds the DataColumns to this collection. |
|   | [Clear](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_Clear.md) | Clears the collection of all DataColumns. |
|   | [Contains](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_Contains.md) | Checks if a DataColumn exists in the collection. |
|   | [CopyTo](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_CopyTo.md) | Copies the included DataColumns to the given array. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_GetEnumerator.md) | Gets an enumerator. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_Remove.md) | Removes a DataColumn from the collection. |
|   | [ReplaceAll](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_ReplaceAll.md) | Replaces all current DataColumns, if any, with the given columns. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsColumnCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)