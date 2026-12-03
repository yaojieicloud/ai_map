# ColumnRemovalCollectionRemove Method

| ColumnRemovalCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the collection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( ColumnRemoval item )
```

##### Parameters
itemType:[Spotfire.Dxp.Data.TransformationsColumnRemoval](T_Spotfire_Dxp_Data_Transformations_ColumnRemoval.md)The object to remove from the collection.
##### Return Value
Type:BooleanTrue if item was successfully removed from the collection; otherwise, false. 

            This method also returns false if item is not found in the original collection.
##### Implements
ICollectionTRemove(T)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnRemovalCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnRemovalCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)