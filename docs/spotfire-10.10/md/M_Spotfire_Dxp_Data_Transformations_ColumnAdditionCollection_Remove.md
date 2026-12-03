# ColumnAdditionCollectionRemove Method

| ColumnAdditionCollectionRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from the collection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Remove( ColumnAddition item )
```

##### Parameters
itemType:[Spotfire.Dxp.Data.TransformationsColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md)The object to remove from the collection.
##### Return Value
Type:Booleantrueifitemwas successfully removed from the collection; otherwise,false.

            This method also returnsfalseifitemis not found in the original collection.
##### Implements
ICollectionTRemove(T)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)