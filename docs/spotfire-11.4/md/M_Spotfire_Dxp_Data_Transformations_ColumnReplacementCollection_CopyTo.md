# ColumnReplacementCollectionCopyTo Method

| ColumnReplacementCollectionCopyTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Copies the elements of the collection to an Array, starting at a particular Array index.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void CopyTo( ColumnReplacement[] array, int arrayIndex )
```

##### Parameters
arrayType:[Spotfire.Dxp.Data.TransformationsColumnReplacement](T_Spotfire_Dxp_Data_Transformations_ColumnReplacement.md)The one-dimensional Array that is the destination of the elements copied 

            from this collection. The Array must have zero-based indexing.arrayIndexType:SystemInt32The zero-based index in array at which copying begins.
##### Implements
ICollectionTCopyTo(T, Int32)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnReplacementCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)