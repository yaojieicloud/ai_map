# ColumnReplacementCollectionRemove Method

| ColumnReplacementCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the collection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( ColumnReplacement item )
```

##### Parameters
itemType:[Spotfire.Dxp.Data.TransformationsColumnReplacement](T_Spotfire_Dxp_Data_Transformations_ColumnReplacement.md)The object to remove from the collection.
##### Return Value
Type:BooleanTrue if item was successfully removed from the collection; otherwise, false. 

            This method also returns false if item is not found in the original collection.
##### Implements
ICollectionTRemove(T)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnReplacementCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)