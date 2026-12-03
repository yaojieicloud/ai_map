# PageableListTCopyTo Method (T, Int32)

| PageableListTCopyTo Method (T, Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Copies the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)to a compatible one-dimensional array, 

            starting at the specified index of the target array.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)CopyTo Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)