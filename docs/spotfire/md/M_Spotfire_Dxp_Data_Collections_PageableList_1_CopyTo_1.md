# PageableListTCopyTo Method (T, Int32)

| PageableListTCopyTo Method (T, Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Copies the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)to a compatible one-dimensional array, 

            starting at the specified index of the target array.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void CopyTo( T[] array, int arrayIndex )
```

##### Parameters
arrayType:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The one-dimensionalArraythat is the destination 

            of the elements copied from List.arrayIndexType:SystemInt32The zero-based index in array at which copying begins.
##### Implements
ICollectionTCopyTo(T, Int32)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thearrayis null |
| ArgumentOutOfRangeException | Thrown if thearrayIndexis less than zero |
| ArgumentException | Thrown if the number of elements in the source[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)is greater than the available space fromarrayIndexto the end of the destination array. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)CopyTo Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)