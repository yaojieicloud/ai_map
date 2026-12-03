# ColumnAdditionCollectionCopyTo Method

| ColumnAdditionCollectionCopyTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Copies the elements of the collection to an Array, starting at a particular Array index.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void CopyTo( ColumnAddition[] array, int arrayIndex )
```

##### Parameters
arrayType:[Spotfire.Dxp.Data.TransformationsColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md)The one-dimensional Array that is the destination of the elements copied 

            from this collection. The Array must have zero-based indexing.arrayIndexType:SystemInt32The zero-based index in the Array, at which to begin copying.
##### Implements
ICollectionTCopyTo(T, Int32)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)